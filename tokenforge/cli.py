"""TokenForge FinOps OSS CLI — multi-provider JSONL analyzer, 28-model pricing & benchmark."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Optional

from .analyzer import analyze_events, analyze_jsonl_file, generate_synthetic_trajectory
from .pricing import MODEL_PRICING, load_custom_pricing
from .reporter import format_terminal_report, render_finops_html


def _cmd_pricing(_args: argparse.Namespace) -> int:
    print(f"{'MODEL':<24} {'PROVIDER':<11} {'IN $/1M':>9} {'CACHE $/1M':>11} {'OUT $/1M':>9} {'DISC%':>7}")
    print("-" * 76)
    for k in sorted(MODEL_PRICING):
        r = MODEL_PRICING[k]
        print(
            f"{r.model:<24} {r.provider:<11} {r.input_per_1m:>9.4f} {r.cached_input_per_1m:>11.4f} "
            f"{r.output_per_1m:>9.4f} {r.cache_discount_pct:>6.1f}%"
        )
    return 0


def _cmd_analyze(args: argparse.Namespace) -> int:
    reg = load_custom_pricing(Path(args.pricing_json)) if args.pricing_json else None
    if args.demo:
        events = generate_synthetic_trajectory(n_events=args.demo_events, seed=42)
        rep = analyze_events(events, pricing_registry=reg)
    else:
        if not args.input:
            raise SystemExit("Pass --input <trace.jsonl> or --demo")
        rep = analyze_jsonl_file(Path(args.input), pricing_registry=reg)

    if args.html:
        render_finops_html(rep, Path(args.html))
    if args.json:
        print(json.dumps(rep.to_dict(), indent=2))
    else:
        print(format_terminal_report(rep))
        if args.html:
            print(f"HTML FinOps tearsheet written to: {args.html}")
    return 0


def _cmd_benchmark(args: argparse.Namespace) -> int:
    events = generate_synthetic_trajectory(n_events=args.events, seed=42)
    _ = analyze_events(events[:200])
    rep = analyze_events(events)
    out = {
        "ok": True,
        "events_analyzed": rep.events_analyzed,
        "elapsed_ms": round(rep.elapsed_ms, 3),
        "throughput_events_per_sec": round(rep.throughput_events_per_sec, 1),
        "total_spend_usd": round(rep.total_spend_usd, 4),
        "recoverable_savings_usd": round(rep.total_recoverable_savings_usd, 4),
        "recoverable_savings_pct": round(rep.recoverable_savings_pct, 2),
    }
    print(json.dumps(out, indent=2))
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="tokenforge", description="TokenForge FinOps (MIT OSS) — AI Agent Cost & Waste Analyzer")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("pricing", help="Display built-in 28-model LLM & prompt-cache pricing registry").set_defaults(func=_cmd_pricing)

    p_an = sub.add_parser("analyze", help="Analyze OpenAI/Anthropic/Gemini/MCP JSONL logs for cost & waste")
    p_an.add_argument("--input", default="", help="Path to JSONL or JSON log file")
    p_an.add_argument("--demo", action="store_true", help="Run on realistic synthetic agent trajectory")
    p_an.add_argument("--demo-events", type=int, default=5000)
    p_an.add_argument("--pricing-json", default="", help="Optional custom model pricing JSON overlay")
    p_an.add_argument("--html", default="", help="Optional HTML FinOps tearsheet output path")
    p_an.add_argument("--json", action="store_true")
    p_an.set_defaults(func=_cmd_analyze)

    p_bm = sub.add_parser("benchmark", help="Run high-throughput FinOps analyzer benchmark")
    p_bm.add_argument("--events", type=int, default=20000)
    p_bm.set_defaults(func=_cmd_benchmark)

    args = ap.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
