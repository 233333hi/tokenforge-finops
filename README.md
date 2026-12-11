# TokenForge FinOps: 1.1M Events/Sec Local AI Agent Cost & Waste Analyzer

![TokenForge Banner](docs/assets/tokenforge-github-og-1280x640.png)

![TokenForge FinOps Live Demo](docs/assets/tokenforge_finops_demo.gif)

**Find where your agent token budget actually goes (prompt-cache misses, oversized tool outputs, and stuck retry loops) without uploading raw logs to a cloud SaaS.**

TokenForge FinOps (MIT OSS Core) is a pure-stdlib Python CLI and library that parses OpenAI, Anthropic, Gemini, and MCP JSONL logs locally at over **1,000,000 events/second** with **0 external runtime dependencies** and **0 cloud telemetry**.

## Why I Built TokenForge

Provider billing pages tell you your spend spiked hours after a stuck coding agent already burned through $50 of uncached prompt tokens. I wanted a fast local CLI that reads raw JSONL logs, shows exact wasted dollars by root cause, and runs offline.

1. **28 Built-In Model & Cache-Discount Rates (`pricing.py`)**: Covers Gemini (`2.5-pro`, `2.5-flash`, `3-pro`), Claude (`opus-4-6`, `sonnet-4-6`, `3-5-haiku`), OpenAI (`gpt-5`, `gpt-4.1`, `o3`, `o4-mini`), DeepSeek, Qwen, Grok, and Llama, plus custom JSON pricing overlays.
2. **Pinpoints Exact Dollar Waste (`analyzer.py`)**:
   - **Prompt-Cache Miss Waste**: Flags repeated uncached prefixes leaving 75%-90% cache discounts unused.
   - **Oversized Tool-Output Bloat**: Highlights noisy tools dumping 6,000+ raw tokens into later turns.
   - **Runaway Retry / Tool Loops**: Spots stuck loops repeating identical calls and quantifies recoverable USD.
3. **Offline Interactive HTML Tearsheets (`reporter.py`)**: Writes self-contained Dark/Light HTML reports with zero external CDNs.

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

# 2. Analyze a 5,000-event demo trajectory + export an interactive HTML FinOps tearsheet
python -m tokenforge.cli analyze --demo --demo-events 5000 --html finops_tearsheet.html

# 3. Audit your own OpenAI / Anthropic / Gemini / MCP JSONL logs
python -m tokenforge.cli analyze --input ./agent_traces.jsonl --html team_audit.html

# 4. Reproduce the 1.1M events/sec benchmark locally
python -m tokenforge.cli benchmark --events 50000
```

## OSS Core vs TokenForge Pro (Hard HTTP 429 Budget Circuit-Breaker)

![TokenForge Pro Feature Card](docs/assets/tokenforge-feature-1200x675.png)

| Capability | TokenForge OSS (MIT, Free) | TokenForge Pro ($29 / $79 / $199) |
|---|:---:|:---:|
| 1.1M ev/s multi-provider JSONL FinOps analyzer | Included | Included |
| 28-model pricing registry + custom JSON overlay | Included | Included |
| Zero-CDN Dark/Light Interactive HTML FinOps Tearsheet | Included | Included |
| **Local `127.0.0.1` HTTP 429 Hard Budget Circuit-Breaker Proxy** (`--session-cap`, `--daily-cap`, `--minute-cap` before upstream billing) | No | **Included** |
| **Atomic SQLite WAL Spend Ledger** + non-loopback `0.0.0.0` refusal | No | **Included** |
| Multi-seat Commercial Licensing & Offline Ed25519 Keys (14-day refund) | MIT | Indie $29 · Pro $79 · Team $199 |

**Get TokenForge Pro (One-Time Offline License, 14-Day Refund Policy):**
- **Direct Checkout (itch.io):** [https://lllooo165.itch.io/tokenforge-pro](https://lllooo165.itch.io/tokenforge-pro)
- **Try Live Browser Sandbox:** [https://caliperdev.site/playgrounds/tokenforge_live_sandbox.html](https://caliperdev.site/playgrounds/tokenforge_live_sandbox.html)
- **Official Storefront & Pricing:** [https://caliperdev.site/pricing.html](https://caliperdev.site/pricing.html)

## Companion Security Firewall

Pair **TokenForge** with **AgentShield Pro** (`0.143 ms` p50, `72` OWASP LLM rules, 6-tool MCP server + v1.1.0 Operator Attribution):
- **AgentShield Pro ($19 / $49 / $149):** [https://lllooo165.itch.io/agentshield-pro](https://lllooo165.itch.io/agentshield-pro)
- **AgentShield MCP Open-Source Repo:** [https://github.com/233333hi/agentshield-mcp](https://github.com/233333hi/agentshield-mcp)

## License

MIT License (see [LICENSE](LICENSE)).
