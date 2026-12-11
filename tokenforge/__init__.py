"""TokenForge FinOps v1.1.0 (OSS Core) — AI Agent Cost, Cache & Multi-Model Routing Optimizer.

Pure Python 3.10+ standard library. Zero external runtime dependencies, zero telemetry.
"""

from .analyzer import (
    FinOpsReport,
    analyze_events,
    analyze_jsonl_file,
    generate_synthetic_trajectory,
)
from .cache_and_routing_optimizer import (
    DEFAULT_ROUTING_TIERS,
    RoutingTierSpec,
    optimize_multi_model_routing,
    run_optimizer_bundle,
    simulate_prompt_cache,
    simulate_runaway_blast_radius,
)
from .pricing import (
    MODEL_PRICING,
    ModelRate,
    calculate_call_cost,
    load_custom_pricing,
    resolve_model_rate,
)
from .reporter import format_terminal_report, render_finops_html

__version__ = "1.1.0"

__all__ = [
    "__version__",
    "MODEL_PRICING",
    "ModelRate",
    "resolve_model_rate",
    "calculate_call_cost",
    "load_custom_pricing",
    "FinOpsReport",
    "analyze_events",
    "analyze_jsonl_file",
    "generate_synthetic_trajectory",
    "DEFAULT_ROUTING_TIERS",
    "RoutingTierSpec",
    "simulate_prompt_cache",
    "simulate_runaway_blast_radius",
    "optimize_multi_model_routing",
    "run_optimizer_bundle",
    "format_terminal_report",
    "render_finops_html",
]
