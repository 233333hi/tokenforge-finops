"""Standalone verification suite for tokenforge-finops (MIT OSS Core)."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tokenforge import (  # noqa: E402
    MODEL_PRICING,
    analyze_events,
    analyze_jsonl_file,
    calculate_call_cost,
    generate_synthetic_trajectory,
    load_custom_pricing,
    render_finops_html,
    resolve_model_rate,
)


def test_28_model_pricing_registry_and_custom_overlay(tmp_path: Path) -> None:
    assert len(MODEL_PRICING) >= 28
    for expected in ("gemini-2.5-pro", "claude-opus-4-6", "claude-sonnet-4-6", "gpt-5", "deepseek-chat", "qwen-max"):
        assert expected in MODEL_PRICING

    # Fuzzy provider prefix & date suffix resolution
    r_claude = resolve_model_rate("anthropic/claude-sonnet-4-6-20260901")
    assert r_claude.model == "claude-sonnet-4-6"
    assert r_claude.cache_discount_pct == 90.0

    # Cached call MUST cost strictly less than uncached call
    uncached_usd, _, _, _ = calculate_call_cost(r_claude, input_tokens=100_000, output_tokens=1_000, cached_tokens=0)
    cached_usd, _, _, _ = calculate_call_cost(r_claude, input_tokens=100_000, output_tokens=1_000, cached_tokens=90_000)
    assert cached_usd < uncached_usd * 0.35

    custom_file = tmp_path / "custom_rates.json"
    custom_file.write_text(
        json.dumps({"internal-coder-v1": {"provider": "self-hosted", "input_per_1m": 0.20, "cached_input_per_1m": 0.05, "output_per_1m": 0.60}}),
        encoding="utf-8",
    )
    reg = load_custom_pricing(custom_file)
    r_custom = resolve_model_rate("internal-coder-v1", registry=reg)
    assert r_custom.provider == "self-hosted"
    assert r_custom.input_per_1m == 0.20


def test_multi_provider_parsing_and_waste_detectors(tmp_path: Path) -> None:
    events = [
        # OpenAI format with zero cache + oversized tool output (56,000 chars ~14k tokens)
        {"ts": 1000, "session_id": "s1", "model": "gpt-5", "tool_name": "dump_logs", "tool_output_chars": 56000,
         "usage": {"prompt_tokens": 22000, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens": 1200}},
        # Gemini usageMetadata format
        {"ts": 1020, "session_id": "s1", "model": "gemini-2.5-pro", "tool_name": "search",
         "usageMetadata": {"promptTokenCount": 18000, "cachedContentTokenCount": 0, "candidatesTokenCount": 900}},
    ]
    # Anthropic runaway identical tool loop (6 consecutive identical calls)
    for i in range(6):
        events.append({
            "ts": 1040 + i * 5,
            "session_id": "s1",
            "model": "claude-opus-4-6",
            "tool_name": "run_tests",
            "usage": {"input_tokens": 20000, "cache_read_input_tokens": 0, "output_tokens": 1500},
        })

    jsonl_path = tmp_path / "trace.jsonl"
    jsonl_path.write_text("\n".join(json.dumps(e) for e in events) + "\n", encoding="utf-8")
    rep = analyze_jsonl_file(jsonl_path)

    assert rep.events_analyzed == 8
    assert rep.total_spend_usd > 1.5
    assert rep.cache_miss_waste_usd > 0.5
    assert rep.tool_bloat_waste_usd > 0.01
    assert rep.loop_spike_waste_usd > 0.5
    assert rep.total_recoverable_savings_usd > 1.0
    assert len(rep.recommendations) >= 2


def test_high_throughput_over_50k_events_per_sec() -> None:
    events = generate_synthetic_trajectory(n_events=20_000, seed=42)
    _ = analyze_events(events[:200])
    rep = analyze_events(events)
    assert rep.events_analyzed == 20_000
    assert rep.throughput_events_per_sec >= 50_000.0, f"Throughput below 50k/s: {rep.throughput_events_per_sec:.1f}"


def test_html_tearsheet_self_contained_and_valid_js(tmp_path: Path) -> None:
    events = generate_synthetic_trajectory(n_events=1_500, seed=7)
    rep = analyze_events(events)
    out_html = tmp_path / "finops_tearsheet.html"
    render_finops_html(rep, out_html)

    txt = out_html.read_text(encoding="utf-8")
    assert '<link rel="icon" href="data:image/svg+xml,' in txt
    assert '<meta name="description"' in txt
    assert not re.search(r'<script[^>]+src=["\']https?://', txt, re.IGNORECASE)
    assert not re.search(r'<link[^>]+href=["\']https?://', txt, re.IGNORECASE)

    scripts = re.findall(r"<script>(.*?)</script>", txt, flags=re.DOTALL)
    node = shutil.which("node")
    if node and scripts:
        js_file = tmp_path / "tearsheet.js"
        js_file.write_text(scripts[0], encoding="utf-8")
        cp = subprocess.run([node, "--check", str(js_file)], capture_output=True, text=True, timeout=15)
        assert cp.returncode == 0, cp.stderr


def test_cli_pricing_analyze_and_benchmark(tmp_path: Path) -> None:
    cp_pr = subprocess.run([sys.executable, "-m", "tokenforge.cli", "pricing"], cwd=str(REPO_ROOT), capture_output=True, text=True, timeout=20)
    assert cp_pr.returncode == 0
    assert "claude-opus-4-6" in cp_pr.stdout and "gemini-2.5-pro" in cp_pr.stdout

    out_html = tmp_path / "cli_report.html"
    cp_an = subprocess.run(
        [sys.executable, "-m", "tokenforge.cli", "analyze", "--demo", "--demo-events", "1000", "--html", str(out_html), "--json"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert cp_an.returncode == 0, cp_an.stderr
    data = json.loads(cp_an.stdout)
    assert data["events_analyzed"] == 1000
    assert out_html.is_file() and out_html.stat().st_size > 4000

    cp_bm = subprocess.run(
        [sys.executable, "-m", "tokenforge.cli", "benchmark", "--events", "10000"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert cp_bm.returncode == 0, cp_bm.stderr
    bm = json.loads(cp_bm.stdout)
    assert bm["ok"] is True and bm["throughput_events_per_sec"] >= 50_000.0
