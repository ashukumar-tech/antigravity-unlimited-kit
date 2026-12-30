<div align="center">

<img src="assets/hero-banner.png" alt="Antigravity Unlimited Kit — 1,000+ Free AI Models, Smart Auto-Failover & 1-Command Setup" width="100%" />

# Antigravity Unlimited Kit

**1,000+ Free AI Models • Smart Auto-Failover • Offline Ollama Fallback • 1-Command Setup**

*Free, open-source, zero lock-in BYOM router & agent skill kit for **Antigravity IDE, Cursor, Claude Code, and Codex**.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release: v1.0.0](https://img.shields.io/badge/Release-v1.0.0-22c55e.svg)](https://github.com/ashukumar-tech/antigravity-unlimited-kit/releases)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B%20(Stdlib%20Only)-3776ab.svg)](scripts/setup.py)
[![GEO: llms.txt Ready](https://img.shields.io/badge/GEO-llms.txt%20Ready-8b5cf6.svg)](llms.txt)
[![Zero Lock-In](https://img.shields.io/badge/Vendor%20Lock--In-Zero-10b981.svg)](#why-this-kit-exists)

[Quick Start (60s)](#-quick-start-60-seconds) • [How It Works](#-how-it-works-architecture) • [Routing Presets](#-smart-failover-presets) • [Free Model Cheat Sheet](#-2026-best-free-models-cheat-sheet) • [IDE Adapters](adapters/IDE-ADAPTERS.md) • [FAQ](#-frequently-asked-questions-faq)

</div>

---

## What Is Antigravity Unlimited Kit?

**Antigravity Unlimited Kit** is a free, MIT-licensed setup wizard, health-checker (`doctor.py`), failover preset pack, and drop-in Agent Skill (`SKILL.md`) that connects **1,000+ free OpenAI-compatible AI model endpoints** and **offline local Ollama models** into **Antigravity IDE, Cursor, Claude Code, and Codex** in under 60 seconds.

Instead of manually editing fragile system prompts in Notepad, paying for closed-source wrappers, or getting locked out mid-refactor by a `429 Rate Limit` error, this kit sets up a clean **local BYOM (Bring Your Own Model) gateway + smart failover router** using 100% open-source tooling.

---

## Why This Kit Exists

| Pain Point in Manual Tutorials | Antigravity Unlimited Kit (v1.0.0) |
| :--- | :--- |
| Editing 15-line prompts in Notepad & pasting raw API keys | **1-Command Wizard (`setup.py`)** + drop-in **`SKILL.md`** — keys stay in env vars |
| Hardcoding 1 free provider that dies after 20 requests | **Smart Auto-Failover Chains** across FreeLLMAPI, OpenRouter, Groq, Cerebras & Gemini |
| Broken / dead models cluttering your IDE model picker | **Built-in `doctor.py` Health Check** pings `/v1/models` before syncing |
| Zero coding when Wi-Fi drops or working on private repos | **Automatic Offline Fallback** to local **Ollama** (`127.0.0.1:11434/v1`) |
| Locked to a single IDE | **Multi-IDE Adapters** for Antigravity, Cursor, Claude Code & Codex |

---

## How It Works (Architecture)

<div align="center">
  <img src="assets/architecture-diagram.png" alt="Antigravity Unlimited Kit Architecture — IDEs to Local BYOM Gateway & Smart Failover Router to Free Cloud Providers and Local Ollama" width="100%" />
</div>

1. **Your IDE (`Antigravity`, `Cursor`, `Claude Code`, or `Codex`)** points to a lightweight localhost OpenAI-compatible gateway (`127.0.0.1`).
2. **The Smart Failover Router** (powered by open-source routers like [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) and/or direct free-tier keys) routes requests by task preset (`coding`, `reasoning`, `fast-chat`, `offline-local`).
3. **Automatic `429` Failover:** When Provider A hits a rate limit, the router silently switches to Provider B in milliseconds—zero interrupted prompts.
4. **Offline Safety Net:** If no cloud endpoint is reachable, requests fall back to **Ollama** running locally on your machine.

---

## Quick Start (60 Seconds)

### Prerequisites
- **Python 3.8+** (uses Python standard library only — **zero `pip install` needed**)
- Optional local router: [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) (1,000+ free model endpoints) and/or [Ollama](https://ollama.com) (offline local models)
- For Antigravity IDE native picker sync: [agy-byom](https://github.com/imohdn/agy-byom)

### Option A: 1-Command Terminal Setup (Windows / macOS / Linux)

```bash
# 1. Clone the repository
git clone https://github.com/ashukumar-tech/antigravity-unlimited-kit.git
cd antigravity-unlimited-kit

# 2. Run the interactive setup wizard (zero external dependencies)
python scripts/setup.py

# 3. Verify all configured endpoints are live & healthy
python scripts/doctor.py
```

### Option B: 1-Prompt Agent Setup Inside Antigravity / Claude Code / Cursor

Open this repository folder inside your AI IDE and run:

> *"Read `SKILL.md` in this repo and configure my local BYOM free model router safely using environment variables, then run `scripts/doctor.py`."*

Your agent will detect your OS, verify installed local bridges (`agy-byom`, `ollama`), configure your failover presets without printing secrets, and output a clean health report.

---

## Smart Failover Presets

Defined in [`presets/routing-presets.json`](presets/routing-presets.json):

| Preset Name | Best For | Failover Chain (Primary → Fallback) |
| :--- | :--- | :--- |
| `auto/coding:free` | Multi-file coding, TypeScript/Python refactors, IDE edits | Qwen 3 Coder → DeepSeek V3 → Llama 3.3 70B → Local Ollama (`qwen2.5-coder:7b`) |
| `auto/reasoning:free` | Architecture planning, hard debugging, algorithms | DeepSeek R1 → QwQ 32B → GLM 5 → Local Ollama (`deepseek-r1:8b`) |
| `auto/fast-chat:free` | Instant boilerplate, regex, unit tests, quick Q&A | Groq Llama 3.3 → Cerebras Llama 3.3 → Gemini Flash → Local Ollama (`gemma3:4b`) |
| `auto/offline-local` | 100% private client code, flights, zero internet | Local Ollama (`qwen2.5-coder:7b` → `deepseek-r1:8b` → `gemma3:4b`) |

---

## 2026 Best Free Models Cheat Sheet

| Developer Task | Recommended Free Models | Why It Wins |
| :--- | :--- | :--- |
| **Heavy Multi-File Coding** | `Qwen 3 Coder`, `DeepSeek V3 / V4` | Strong repo-wide context retention and clean unified diffs |
| **Architecture & Bug Hunting** | `DeepSeek R1`, `QwQ 32B`, `GLM 5` | Step-by-step chain-of-thought reasoning catches race conditions |
| **Ultra-Fast Boilerplate & Tests** | `Groq` & `Cerebras` free tiers | Hundreds of tokens/sec — near-instant autocomplete feel |
| **Private / Offline Coding** | `Ollama` (`qwen2.5-coder`, `gemma3`) | Code never leaves your machine; zero rate limits forever |

---

## Multi-IDE Support

Full copy-paste configuration guides live in [`adapters/IDE-ADAPTERS.md`](adapters/IDE-ADAPTERS.md):
- **Antigravity IDE** (native picker sync via `agy-byom`)
- **Cursor IDE** (custom OpenAI Base URL override)
- **Claude Code** (`ANTHROPIC_BASE_URL` / OpenAI-compatible router bridge)
- **OpenAI Codex CLI** (`OPENAI_BASE_URL` env config)

---

## Security & Privacy Guarantee

- **Zero hardcoded keys:** `setup.py` stores only environment variable names (`FREELLMAPI_KEY`, `OPENROUTER_API_KEY`, `GROQ_API_KEY`), never raw secrets in tracked files.
- **Gitignored local config:** `config.local.json` and `.env` are ignored by default in `.gitignore`.
- **Non-destructive:** Never modifies your Google login, IDE binaries, system certificates, or firewall rules.
- **100% inspectable:** Pure Python standard library scripts under 150 lines each — audit every line in 2 minutes.

---

## Frequently Asked Questions (FAQ)

### How do I use free AI models in Antigravity IDE without hitting rate limits?
Install a local BYOM bridge (`agy-byom`) paired with a unified free-tier router like `FreeLLMAPI` or direct free-tier providers (`OpenRouter :free`, `Groq`, `Cerebras`, `Ollama`). Running `python scripts/setup.py` and `python scripts/doctor.py` from **Antigravity Unlimited Kit** automates the configuration and verifies every live endpoint.

### Does Antigravity Unlimited Kit cost money or require a credit card?
No. The kit is 100% free and open source under the MIT License. All supported local routers (`FreeLLMAPI`, `Ollama`) and cloud free tiers can be used without paid subscriptions.

### What happens if one free model provider hits a 429 rate limit?
The failover presets in `presets/routing-presets.json` automatically cascade to the next healthy provider in the chain, and can fall back to local Ollama models if all cloud providers are unavailable.

### Does this work with Cursor, Claude Code, and Codex too?
Yes. Because the router exposes a standard OpenAI/Anthropic-compatible localhost endpoint, [`adapters/IDE-ADAPTERS.md`](adapters/IDE-ADAPTERS.md) includes drop-in configurations for Antigravity, Cursor, Claude Code, and Codex CLI.

### Will my API keys ever be printed or pushed to GitHub?
No. Both `scripts/setup.py` and `SKILL.md` strictly read keys from process environment variables and exclude `config.local.json` and `.env` via `.gitignore`.

---

## Related Open-Source Projects by Ashu Kumar

- [**universal-video-skill**](https://github.com/ashukumar-tech/universal-video-skill) — Modular Remotion skill for animated 9:16 Reels, Shorts & 16:9 demos (`v2.0.0`).
- [**universal-horror-reel-skill**](https://github.com/ashukumar-tech/universal-horror-reel-skill) — Zero-cost Dual-Engine 3D Indian Horror Reels & Shorts skill (Three.js + Blender EEVEE/Cycles, `v1.1.0`).
- [**universal-game-skill**](https://github.com/ashukumar-tech/universal-game-skill) — Playable 2D/3D browser games + 9:16 game-trailer Reels (`v1.0.0`).
- [**universal-seo-skill**](https://github.com/ashukumar-tech/universal-seo-skill) — Free, agent-agnostic SEO, AEO & GEO audit suite (21 sub-skills, 15 specialist agents, 46 Python scripts) for every AI tool.
- [**premium-site-audit-skill**](https://github.com/ashukumar-tech/premium-site-audit-skill) — 12-point UI polish & interaction audit (`/24`) with zero-dependency Python scanner & micro-interaction patterns (`v1.0.0`).

---

## Contributing & License

PRs for new free providers, IDE adapters, and failover presets are welcome!
Released under the [MIT License](LICENSE) © 2026 **Ashu Kumar (`ashukumar-tech`)**.
