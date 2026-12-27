#!/usr/bin/env python3
"""
Antigravity Unlimited Kit - Endpoint Health Checker (doctor.py)
Pings configured OpenAI-compatible routers and local Ollama endpoints,
verifies live models, and filters out dead or rate-limited routes.
Uses Python 3 standard library only (zero pip installs required).
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

CONFIG_FILE = Path.cwd() / "config.local.json"


def check_endpoint(name: str, base_url: str, api_key: str = "", timeout: int = 8):
    url = base_url.rstrip("/") + "/models"
    headers = {"User-Agent": "antigravity-unlimited-kit-doctor/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(url, headers=headers, method="GET")
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            latency_ms = int((time.time() - start) * 1000)
            body = json.loads(resp.read().decode("utf-8", errors="replace"))
            models = body.get("data", []) if isinstance(body, dict) else []
            return {
                "name": name,
                "status": "HEALTHY",
                "http_code": resp.status,
                "latency_ms": latency_ms,
                "model_count": len(models),
                "sample_models": [m.get("id", "") for m in models[:5] if isinstance(m, dict)],
            }
    except urllib.error.HTTPError as e:
        return {
            "name": name,
            "status": "AUTH_OR_LIMIT_ERROR",
            "http_code": e.code,
            "latency_ms": int((time.time() - start) * 1000),
            "error": f"HTTP {e.code}: {e.reason}",
        }
    except Exception as e:
        return {
            "name": name,
            "status": "UNREACHABLE",
            "http_code": 0,
            "latency_ms": int((time.time() - start) * 1000),
            "error": str(e),
        }


def main():
    parser = argparse.ArgumentParser(description="Verify health of free LLM endpoints before syncing to your IDE.")
    parser.add_argument("--config", default=str(CONFIG_FILE), help="Path to config.local.json")
    parser.add_argument("--json", action="store_true", help="Output raw JSON report")
    args = parser.parse_args()

    cfg_path = Path(args.config)
    endpoints = []

    if cfg_path.exists():
        data = json.loads(cfg_path.read_text(encoding="utf-8"))
        for p in data.get("providers", []):
            key_env = p.get("api_key_env", "")
            api_key = os.environ.get(key_env, "") if key_env else p.get("api_key", "")
            endpoints.append((p["name"], p["base_url"], api_key))
    else:
        # Default local probes if user hasn't run setup.py yet
        endpoints = [
            ("FreeLLMAPI (Local)", "http://127.0.0.1:18080/v1", os.environ.get("FREELLMAPI_KEY", "")),
            ("Ollama (Local)", "http://127.0.0.1:11434/v1", ""),
        ]

    results = [check_endpoint(name, url, key) for name, url, key in endpoints]

    if args.json:
        print(json.dumps(results, indent=2))
        return

    print("\n=== Antigravity Unlimited Kit :: Doctor Report ===\n")
    healthy = 0
    for r in results:
        icon = "[OK]" if r["status"] == "HEALTHY" else "[!!]"
        if r["status"] == "HEALTHY":
            healthy += 1
            print(f"{icon} {r['name']} — {r['model_count']} models live ({r['latency_ms']}ms)")
            if r["sample_models"]:
                print(f"     Sample: {', '.join(r['sample_models'])}")
        else:
            print(f"{icon} {r['name']} — {r['status']} ({r.get('error', 'unknown')})")

    print(f"\nSummary: {healthy}/{len(results)} provider endpoints healthy.\n")
    sys.exit(0 if healthy > 0 else 1)


if __name__ == "__main__":
    main()
