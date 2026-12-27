#!/usr/bin/env python3
"""
Antigravity Unlimited Kit - 1-Command Cross-Platform Setup Wizard (setup.py)
Safely configures local BYOM providers (FreeLLMAPI, OpenRouter, Groq, Cerebras,
Google AI Studio, Ollama) without printing or leaking API keys.
Uses Python 3 standard library only (Windows, macOS, Linux).
"""

import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_OUT = ROOT / "config.local.json"
PRESETS_FILE = ROOT / "presets" / "routing-presets.json"


def detect_environment():
    os_name = platform.system()
    has_agy_byom = shutil.which("agy-byom") is not None
    has_ollama = shutil.which("ollama") is not None
    return {
        "os": os_name,
        "python": platform.python_version(),
        "agy_byom_installed": has_agy_byom,
        "ollama_installed": has_ollama,
    }


def prompt_yes_no(question: str, default: bool = True) -> bool:
    suffix = " [Y/n]: " if default else " [y/N]: "
    ans = input(question + suffix).strip().lower()
    if not ans:
        return default
    return ans in ("y", "yes")


def main():
    print("\n====================================================")
    print("  Antigravity Unlimited Kit :: 1-Command Setup v1.0")
    print("  100% Open Source (MIT) • Zero Lock-In")
    print("====================================================\n")

    env = detect_environment()
    print(f"Detected OS: {env['os']} | Python {env['python']}")
    print(f"agy-byom CLI: {'FOUND' if env['agy_byom_installed'] else 'NOT FOUND (install via github.com/imohdn/agy-byom)'}")
    print(f"Ollama CLI:   {'FOUND' if env['ollama_installed'] else 'NOT FOUND (optional offline fallback)'}\n")

    providers = []

    if prompt_yes_no("1. Add FreeLLMAPI local router (1,000+ free models)?", default=True):
        base_url = input("   FreeLLMAPI Base URL [http://127.0.0.1:18080/v1]: ").strip() or "http://127.0.0.1:18080/v1"
        providers.append({
            "name": "freellmapi",
            "base_url": base_url,
            "api_key_env": "FREELLMAPI_KEY",
            "mode": "unified_router"
        })

    if prompt_yes_no("2. Add Ollama offline local fallback (http://127.0.0.1:11434/v1)?", default=env["ollama_installed"]):
        providers.append({
            "name": "ollama-local",
            "base_url": "http://127.0.0.1:11434/v1",
            "api_key_env": "",
            "mode": "offline_local"
        })

    if prompt_yes_no("3. Add OpenRouter :free cloud tier (uses OPENROUTER_API_KEY env var)?", default=False):
        providers.append({
            "name": "openrouter-free",
            "base_url": "https://openrouter.ai/api/v1",
            "api_key_env": "OPENROUTER_API_KEY",
            "mode": "cloud_free"
        })

    if prompt_yes_no("4. Add Groq ultra-fast free tier (uses GROQ_API_KEY env var)?", default=False):
        providers.append({
            "name": "groq-free",
            "base_url": "https://api.groq.com/openai/v1",
            "api_key_env": "GROQ_API_KEY",
            "mode": "cloud_free"
        })

    config = {
        "schema_version": "1.0.0",
        "generated_on": env["os"],
        "presets_ref": "presets/routing-presets.json",
        "providers": providers,
    }
    CONFIG_OUT.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"\n[OK] Saved local config to {CONFIG_OUT.name} (gitignored, no raw keys stored).")

    print("\nRunning health check (scripts/doctor.py)...")
    subprocess.run([os.sys.executable, str(ROOT / "scripts" / "doctor.py"), "--config", str(CONFIG_OUT)])

    print("Next step: Follow adapters/IDE-ADAPTERS.md or drop SKILL.md into Antigravity to sync verified models.\n")


if __name__ == "__main__":
    main()
