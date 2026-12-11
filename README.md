# TokenForge FinOps v1.1.0: Local AI Agent Cost Analyzer, Prompt-Cache & Model-Routing Optimizer

![TokenForge Banner](docs/assets/tokenforge-github-og-1280x640.png)

![TokenForge FinOps Live Demo](docs/assets/tokenforge_finops_demo.gif)

**Find where your agent token budget actually goes (prompt-cache misses, TTL evictions, oversized tool outputs, stuck retry loops, and oversized frontier model routing) without uploading raw logs to a cloud SaaS.**

TokenForge FinOps v1.1.0 (MIT OSS Core) is a pure-stdlib Python CLI and library that parses OpenAI, Anthropic, Gemini, and MCP JSONL logs locally at over **1,000,000 events/second** with **0 external runtime dependencies** and **0 cloud telemetry**.

## Why I Built TokenForge

Provider billing pages tell you your spend spiked hours after a stuck coding agent already burned through $50 of uncached prompt tokens. I wanted a fast local CLI that reads raw JSONL logs, models exact prompt-cache break-even turns and multi-model task routing, shows wasted dollars by root cause, and runs offline.

1. **28 Built-In Model & Cache-Discount Rates (`pricing.py`)**: Covers Gemini (`2.5-pro`, `2.5-flash`, `3-pro`), Claude (`opus-4-6`, `sonnet-4-6`, `3-5-haiku`), OpenAI (`gpt-5`, `gpt-4.1`, `o3`, `o4-mini`), DeepSeek, Qwen, Grok, and Llama, plus custom JSON pricing overlays.
2. **Prompt-Cache Break-Even & Multi-Model Routing Optimizer (`cache_and_routing_optimizer.py`, *new in v1.1.0*)**:
   - Models Anthropic `1.25x` ephemeral cache writes (`0.10x` reads -> `0.28` reads break-even), OpenAI/Gemini/DeepSeek `1.0x` automatic prefix caching, and mid-session TTL eviction drag.
   - Calculates 3-tier task routing savings (`T1` trivial -> Flash/Mini/DeepSeek, `T2` coding -> Sonnet/Pro, `T3` complex -> Frontier) and runaway loop blast radius under HTTP 429 session caps.
3. **Pinpoints Exact Dollar Waste (`analyzer.py`)**:
   - **Prompt-Cache Miss Waste**: Flags repeated uncached prefixes leaving 75%-90% cache discounts unused.
   - **Oversized Tool-Output Bloat**: Highlights noisy tools dumping 6,000+ raw tokens into later turns.
   - **Runaway Retry / Tool Loops**: Spots stuck loops repeating identical calls and quantifies recoverable USD.
4. **Offline Interactive HTML Tearsheets (`reporter.py`)**: Writes self-contained Dark/Light HTML reports with zero external CDNs.

## Verified Benchmarks (Windows x64, Python 3.13, Pure Stdlib)

| Benchmark | Measured Result | Notes |
|---|---:|---|
| **50,000-Event Multi-Provider Audit** | **45.24 ms (`1,105,258 ev/s`)** | Independent QA CLI verification |
| **Built-In Model Pricing Registry** | **28 Models** | Gemini, Claude, GPT/o-series, DeepSeek, Qwen |
| **Core Runtime Dependencies** | **0 External Packages** | Pure Python 3.10+ standard library |
| **Telemetry / Cloud Uploads** | **0 Bytes** | 100% deterministic local analysis |

## 30-Second Quickstart

```bash
# Zero external dependencies required
pip install -e .

# 1. Run built-in E2E self-test (28 models, analyzer, cache/routing optimizer)
python -m tokenforge.cli self-test

# 2. Simulate prompt-cache break-even & multi-model task routing savings
python -m tokenforge.cli optimize-routing --model claude-sonnet-4-6 --turns 12 --cache-hit-rate 0.85 --tasks-per-day 1000 --json

# 3. Analyze a 5,000-event demo trajectory + export an interactive HTML FinOps tearsheet
python -m tokenforge.cli analyze --demo --demo-events 5000 --html finops_tearsheet.html

# 4. Reproduce the 1.1M events/sec benchmark locally
python -m tokenforge.cli benchmark --events 50000
```

## OSS Core v1.1.0 vs TokenForge Pro v1.1.0 (Hard HTTP 429 Budget Circuit-Breaker)

![TokenForge Pro Feature Card](docs/assets/tokenforge-feature-1200x675.png)

| Capability | TokenForge OSS v1.1.0 (MIT, Free) | TokenForge Pro v1.1.0 ($29 / $79 / $199) |
|---|:---:|:---:|
| 1.1M ev/s multi-provider JSONL FinOps analyzer + 28-model registry | Included | Included |
| **Prompt-Cache Break-Even & Multi-Model Routing Optimizer (`optimize-routing`)** | **Included** | **Included** |
| Zero-CDN Dark/Light Interactive HTML FinOps Tearsheet | Included | Included |
| **Local `127.0.0.1` HTTP 429 Hard Budget Circuit-Breaker Proxy** (`--session-cap`, `--daily-cap`, `--minute-cap` before upstream billing) | No | **Included** |
| **Atomic SQLite WAL Spend Ledger** + non-loopback `0.0.0.0` refusal | No | **Included** |
| Multi-seat Commercial Licensing & Offline Ed25519 Keys (14-day refund) | MIT | Indie $29 · Pro $79 · Team $199 |

**Get TokenForge Pro v1.1.0 (One-Time Offline License, 14-Day Refund Policy):**
- **Direct Checkout (itch.io):** [https://lllooo165.itch.io/tokenforge-pro](https://lllooo165.itch.io/tokenforge-pro)
- **Try Live Browser Sandbox:** [https://caliperdev.site/playgrounds/tokenforge_live_sandbox.html](https://caliperdev.site/playgrounds/tokenforge_live_sandbox.html)
- **AI Developer Tools Portal & Pricing:** [https://caliperdev.site/devtools.html](https://caliperdev.site/devtools.html) · [https://caliperdev.site/pricing.html](https://caliperdev.site/pricing.html)

## Companion Security Firewall

Pair **TokenForge** with **AgentShield Pro** (`0.143 ms` p50, `72` OWASP LLM rules, 6-tool MCP server + v1.1.0 Operator Attribution):
- **AgentShield Pro ($19 / $49 / $149):** [https://lllooo165.itch.io/agentshield-pro](https://lllooo165.itch.io/agentshield-pro)
- **AgentShield MCP Open-Source Repo:** [https://github.com/233333hi/agentshield-mcp](https://github.com/233333hi/agentshield-mcp)

## License

MIT License (see [LICENSE](LICENSE)).
