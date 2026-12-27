# GitHub SEO, AEO & GEO Launch Playbook (`antigravity-unlimited-kit`)

Use these exact metadata settings when pushing to `https://github.com/ashukumar-tech/antigravity-unlimited-kit` so the repository ranks on **Google Search**, **GitHub Search**, **Perplexity**, and **ChatGPT Search**.

---

## 1. GitHub "About" Description (Copy-Paste Exact)
> Free, open-source 1-command BYOM router & Agent Skill kit to unlock 1,000+ free AI models with smart auto-failover & offline Ollama fallback in Antigravity IDE, Cursor, Claude Code & Codex.

## 2. GitHub Topics (Add All 15 High-Search Tags)
`antigravity` · `antigravity-ide` · `free-llm` · `byom` · `ai-coding` · `llm-router` · `ollama` · `cursor` · `claude-code` · `codex` · `openrouter` · `deepseek` · `agent-skill` · `open-source` · `llms-txt`

## 3. Social Preview Image (1280×640 / 16:9)
- Go to **Repo Settings → General → Social preview → Edit → Upload an image**
- Upload **`assets/hero-banner.png`** — this ensures rich card previews on X/Twitter, LinkedIn, Reddit, WhatsApp, and YouTube description links.

## 4. One-Minute Push Commands (Run in Antigravity Terminal)
```bash
cd antigravity-unlimited-kit
git init
git add .
git commit -m "feat: launch Antigravity Unlimited Kit v1.0.0 (1-command setup, doctor, presets, SKILL.md, llms.txt)"
git branch -M main
gh repo create ashukumar-tech/antigravity-unlimited-kit --public --source=. --push
```

## 5. Create Release `v1.0.0` (Boosts GitHub SEO & Badge)
```bash
gh release create v1.0.0 --title "v1.0.0 — 1,000+ Free AI Models & Smart Auto-Failover" --notes "Initial public release: 1-command Python stdlib setup wizard, doctor.py endpoint health checker, smart failover presets, drop-in SKILL.md, multi-IDE adapters, and llms.txt GEO manifest."
```
