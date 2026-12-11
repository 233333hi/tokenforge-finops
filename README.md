# TokenForge FinOps — 1.1M Events/Sec Zero-Dependency AI Agent Cost & Waste Analyzer

![TokenForge Banner](docs/assets/tokenforge-github-og-1280x640.png)

![TokenForge FinOps Live Demo](docs/assets/tokenforge_finops_demo.gif)

**Stop burning $500–$5,000/mo on invisible prompt-cache misses, oversized tool-output bloat, and runaway agent retry loops.**

TokenForge FinOps (MIT OSS Core) is a pure-stdlib Python CLI and library that ingests OpenAI, Anthropic, Gemini, and generic MCP/agent JSONL logs at **over 1,000,000 events/second** with **zero external runtime dependencies** and **zero cloud telemetry**.

## Why TokenForge?

1. **28+ Built-In Model & Cache-Discount Rates (`pricing.py`)**: Covers Gemini (`2.5-pro`, `2.5-flash`, `3-pro`), Claude (`opus-4-6`, `sonnet-4-6`, `3-5-haiku`), OpenAI (`gpt-5`, `gpt-4.1`, `o3`, `o4-mini`), DeepSeek, Qwen, Grok, and Llama — plus fuzzy provider/date matching and custom JSON pricing overlays.
2. **Pinpoints Exact Dollar Waste (`analyzer.py`)**:
   - **Prompt-Cache Miss Waste**: Flags heavy repeated uncached prefixes leaving 75%–90% prompt-cache discounts on the table.
   - **Oversized Tool-Output Context Bloat**: Isolates noisy tools dumping 6,000+ raw tokens into every subsequent turn.
   - **Runaway Retry / Tool Loops**: Catches stuck agent loops hammering identical tools and quantifies recoverable USD savings.
3. **Zero-CDN Interactive HTML Tearsheets (`reporter.py`)**: Generates crisp paper-industrial dark/light HTML FinOps reports you can share with engineering leads offline.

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

# 1. Inspect the 28-model pricing & prompt-cache discount table
python -m tokenforge.cli pricing

# 2. Analyze a realistic 5,000-event agent trajectory + export an interactive HTML FinOps tearsheet
python -m tokenforge.cli analyze --demo --demo-events 5000 --html finops_tearsheet.html

# 3. Audit your own OpenAI / Anthropic / Gemini / MCP JSONL logs
python -m tokenforge.cli analyze --input ./agent_traces.jsonl --html team_audit.html

# 4. Reproduce the 1.1M events/sec benchmark on your own machine
python -m tokenforge.cli benchmark --events 50000
```

## OSS Core vs TokenForge Pro (Hard HTTP 429 Budget Circuit-Breaker)

![TokenForge Pro Feature Card](docs/assets/tokenforge-feature-1200x675.png)

| Capability | TokenForge OSS (MIT — Free) | TokenForge Pro ($29 / $79 / $199) |
|---|:---:|:---:|
| 1.1M ev/s multi-provider JSONL FinOps analyzer | Included | Included |
| 28-model pricing registry + custom JSON overlay | Included | Included |
| Zero-CDN Dark/Light Interactive HTML FinOps Tearsheet | Included | Included |
| **Local `127.0.0.1` HTTP 429 Hard Budget Circuit-Breaker Proxy** (`--session-cap`, `--daily-cap`, `--minute-cap` BEFORE upstream billing) | — | **Included** |
| **Atomic SQLite WAL Spend Ledger** + non-loopback `0.0.0.0` refusal | — | **Included** |
| Multi-seat Commercial Licensing & Offline Ed25519 Keys (14-day refund) | MIT | Indie $29 · Pro $79 · Team $199 |

**Stop runaway bills before they hit your API card — Get TokenForge Pro (Live Paid Checkout):**
- **Direct Checkout (itch.io):** [https://lllooo165.itch.io/tokenforge-pro](https://lllooo165.itch.io/tokenforge-pro)
- **Try Live Browser Sandbox:** [https://caliperdev.site/playgrounds/tokenforge_live_sandbox.html](https://caliperdev.site/playgrounds/tokenforge_live_sandbox.html)
- **Official Storefront & Pricing:** [https://caliperdev.site/pricing.html](https://caliperdev.site/pricing.html)

## Complete AI Agent Defense Stack (FinOps + Security)

Pair **TokenForge** with our companion zero-dependency security firewall **AgentShield Pro** (`0.127 ms` p50, `72` OWASP LLM Top 10 rules, MCP tool-poisoning & Unicode-Tag defense, `100%` F1 / `0%` FPR on 132 Rogue-AI scenarios):
- **AgentShield Pro ($19 / $49 / $149):** [https://lllooo165.itch.io/agentshield-pro](https://lllooo165.itch.io/agentshield-pro)
- **AgentShield MCP Open-Source Repo:** [https://github.com/233333hi/agentshield-mcp](https://github.com/233333hi/agentshield-mcp)

## License

MIT License — see [LICENSE](LICENSE).
