"""TokenForge FinOps (OSS Core) — 1.1M Events/Sec AI Agent Token Cost & Waste Analyzer.

Pure Python 3.10+ standard library. Zero external runtime dependencies, zero telemetry.
"""

from .analyzer import (
    FinOpsReport,
    analyze_events,
    analyze_jsonl_file,
    generate_synthetic_trajectory,
)
from .pricing import (
    MODEL_PRICING,
    ModelRate,
    calculate_call_cost,
    load_custom_pricing,
    resolve_model_rate,
)
from .reporter import format_terminal_report, render_finops_html

__version__ = "1.0.0"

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
    "format_terminal_report",
    "render_finops_html",
]
