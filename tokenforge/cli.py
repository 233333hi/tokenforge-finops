"""TokenForge FinOps OSS v1.1.0 CLI — multi-provider JSONL analyzer, pricing, cache/routing optimizer & benchmark."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Optional

from .analyzer import analyze_events, analyze_jsonl_file, generate_synthetic_trajectory
from .cache_and_routing_optimizer import (
    optimize_multi_model_routing,
    run_optimizer_bundle,
    simulate_prompt_cache,
)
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


def _cmd_optimize_routing(args: argparse.Namespace) -> int:
    reg = load_custom_pricing(Path(args.pricing_json)) if args.pricing_json else None
    rep = run_optimizer_bundle(
        cache_model=args.model,
        prefix_tokens=args.prefix_tokens,
        dynamic_input_tokens=args.dynamic_tokens,
        output_tokens=args.output_tokens,
        turns_per_session=args.turns,
        cache_hit_rate=args.cache_hit_rate,
        ttl_evictions=args.ttl_evictions,
        tasks_per_day=args.tasks_per_day,
        baseline_model=args.baseline_model,
        t1_model=args.t1_model,
        t2_model=args.t2_model,
        t3_model=args.t3_model,
        session_cap_usd=args.session_cap,
        pricing_registry=reg,
    )
    if args.json:
        print(json.dumps(rep, indent=2))
    else:
        pc = rep["prompt_cache_simulation"]
        rt = rep["multi_model_routing"]
        print(
            f"Prompt Cache ({pc['model']}): save {pc['session_economics']['savings_pct']:.1f}% "
            f"(${pc['monthly_economics']['savings_usd']:,.2f}/mo, break-even={pc['break_even']['reads_per_write_exact']} reads)"
        )
        print(
            f"Multi-Model Routing ({rt['tasks_per_day']}/day vs {rt['baseline_model']}): "
            f"save {rt['monthly_economics']['savings_pct']:.1f}% (${rt['monthly_economics']['savings_usd']:,.2f}/mo)"
        )
    return 0


def _cmd_self_test(_args: argparse.Namespace) -> int:
    events = generate_synthetic_trajectory(n_events=5000, seed=42)
    _ = analyze_events(events[:200])
    an = analyze_events(events)
    c0 = simulate_prompt_cache(model="claude-sonnet-4-6", cache_hit_rate=0.0, turns_per_session=10)
    c85 = simulate_prompt_cache(model="claude-sonnet-4-6", cache_hit_rate=0.85, turns_per_session=10)
    rt = optimize_multi_model_routing(tasks_per_day=1000, baseline_model="claude-opus-4-6", session_cap_usd=2.0)
    ok = (
        len(MODEL_PRICING) >= 28
        and an.throughput_events_per_sec >= 50_000.0
        and c85["session_economics"]["savings_usd"] > c0["session_economics"]["savings_usd"]
        and rt["monthly_economics"]["savings_usd"] > 0.0
        and rt["runaway_blast_radius"]["capped_loop_usd"] <= 2.0 + 1e-9
    )
    print(
        json.dumps(
            {
                "ok": ok,
                "version": "1.1.0",
                "models_registered": len(MODEL_PRICING),
                "analyzer_events_per_sec": round(an.throughput_events_per_sec, 1),
                "routing_savings_pct": rt["monthly_economics"]["savings_pct"],
            },
            indent=2,
        )
    )
    return 0 if ok else 1


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="tokenforge", description="TokenForge FinOps v1.1.0 (MIT OSS) — AI Agent Cost & Routing Optimizer")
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

    p_opt = sub.add_parser("optimize-routing", help="Simulate prompt-cache break-even & multi-model task routing")
    p_opt.add_argument("--model", default="claude-sonnet-4-6")
    p_opt.add_argument("--prefix-tokens", type=int, default=12000)
    p_opt.add_argument("--dynamic-tokens", type=int, default=2000)
    p_opt.add_argument("--output-tokens", type=int, default=800)
    p_opt.add_argument("--turns", type=int, default=12)
    p_opt.add_argument("--cache-hit-rate", type=float, default=0.85)
    p_opt.add_argument("--ttl-evictions", type=int, default=0)
    p_opt.add_argument("--tasks-per-day", type=int, default=1000)
    p_opt.add_argument("--baseline-model", default="claude-opus-4-6")
    p_opt.add_argument("--t1-model", default="gemini-2.5-flash")
    p_opt.add_argument("--t2-model", default="claude-sonnet-4-6")
    p_opt.add_argument("--t3-model", default="claude-opus-4-6")
    p_opt.add_argument("--session-cap", type=float, default=2.0)
    p_opt.add_argument("--pricing-json", default="")
    p_opt.add_argument("--json", action="store_true")
    p_opt.set_defaults(func=_cmd_optimize_routing)

    sub.add_parser("self-test", help="Run E2E self verification").set_defaults(func=_cmd_self_test)

    args = ap.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
