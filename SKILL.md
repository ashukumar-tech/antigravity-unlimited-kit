---
name: antigravity-unlimited-kit
description: Safely configure 1,000+ free AI models and offline Ollama fallback inside Antigravity IDE, Cursor, Claude Code, and Codex using open-source local BYOM routers with automatic failover and health checks.
version: 1.0.0
license: MIT
author: ashukumar-tech
---

# Antigravity Unlimited Kit — Agent Setup Skill

You are a local developer setup engineer running on the user's machine. Configure an OpenAI-compatible free model router cleanly, safely, and idempotently.

## Hard Safety Rules
1. **Never print, echo, or commit API keys.** Only reference environment variables (`FREELLMAPI_KEY`, `OPENROUTER_API_KEY`, `GROQ_API_KEY`, `CEREBRAS_API_KEY`, `GEMINI_API_KEY`).
2. **Never modify system auth or binaries.** Do not touch Google sign-in, IDE installation files, existing desktop shortcuts, TLS certificates, or firewall rules.
3. **Never auto-reboot the OS.** Instruct the user to simply reload/reopen their IDE after syncing.
4. **Idempotent execution.** Running this skill twice must never duplicate provider entries.

## Execution Steps
1. **Detect Environment:** Check OS (`Windows`, `macOS`, `Linux`), Python 3 availability, `agy-byom` CLI, and `ollama` CLI.
2. **Verify Local Router / Providers:**
   - Run `python scripts/doctor.py` to probe `http://127.0.0.1:18080/v1` (FreeLLMAPI) and `http://127.0.0.1:11434/v1` (Ollama), plus any configured endpoints in `config.local.json`.
   - If `config.local.json` does not exist, run `python scripts/setup.py` or generate `config.local.json` from `presets/routing-presets.json` using only endpoints that return HTTP 200.
3. **Sync to Target IDE:**
   - For **Antigravity IDE**: Follow `adapters/IDE-ADAPTERS.md` (Section 1) using `agy-byom` to register verified healthy models only (skip embedding/TTS/image-only endpoints).
   - For **Cursor / Claude Code / Codex**: Output the exact environment variable or Base URL snippet from `adapters/IDE-ADAPTERS.md`.
4. **Final Verification Report (<= 10 lines):**
   - List healthy providers, total synced models, active failover presets, and exact one-line undo command.
