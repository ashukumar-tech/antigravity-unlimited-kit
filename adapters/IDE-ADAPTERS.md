# Multi-IDE Adapter Guides

Use your single local free-model router across **Antigravity IDE, Cursor, Claude Code, and Codex CLI**.

---

## 1. Antigravity IDE (via `agy-byom`)

1. Install the open-source BYOM bridge from [`imohdn/agy-byom`](https://github.com/imohdn/agy-byom).
2. Run `python scripts/doctor.py` to confirm your local router (`http://127.0.0.1:18080/v1` or `http://127.0.0.1:11434/v1`) is healthy.
3. Register the verified provider using environment variables (never hardcode keys in history):

```bash
# Example: FreeLLMAPI local router
export BYOM_API_KEY="$FREELLMAPI_KEY"
agy-byom add --name freellmapi --base-url http://127.0.0.1:18080/v1 --api-key-env BYOM_API_KEY
agy-byom sync
```

4. Reload Antigravity IDE and select `auto/coding:free` or `auto/reasoning:free` from the model picker.
5. **Undo anytime:** `agy-byom remove --name freellmapi && agy-byom sync`

---

## 2. Cursor IDE

1. Open **Cursor Settings → Models → OpenAI API Key**.
2. Toggle **Override OpenAI Base URL** ON and set:
   - Local FreeLLMAPI: `http://127.0.0.1:18080/v1`
   - Local Ollama: `http://127.0.0.1:11434/v1`
   - Cloud OpenRouter: `https://openrouter.ai/api/v1`
3. Paste your local unified router token (or `ollama` for local Ollama).
4. Add model IDs from `presets/routing-presets.json` (e.g., `qwen/qwen3-coder:free`, `deepseek/deepseek-r1:free`).

---

## 3. Claude Code (Anthropic-Compatible Router)

Point Claude Code to any Anthropic-compatible `/v1/messages` router (such as FreeLLMAPI):

```bash
export ANTHROPIC_BASE_URL="http://127.0.0.1:18080"
export ANTHROPIC_API_KEY="$FREELLMAPI_KEY"
claude
```

---

## 4. OpenAI Codex CLI

Point Codex CLI directly to your localhost OpenAI-compatible router:

```bash
export OPENAI_BASE_URL="http://127.0.0.1:18080/v1"
export OPENAI_API_KEY="$FREELLMAPI_KEY"
codex
```
