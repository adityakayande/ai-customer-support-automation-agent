#!/usr/bin/env python3
"""Verify an OpenRouter API key and run a low-cost chat-completion smoke test."""

from __future__ import annotations

import argparse
import getpass
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "google/gemini-2.5-flash-lite"


def request_json(url: str, api_key: str, method: str = "GET", payload: dict | None = None) -> dict:
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from OpenRouter: {details[:1200]}") from None
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error contacting OpenRouter: {exc.reason}") from None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL))
    parser.add_argument("--skip-key-check", action="store_true")
    args = parser.parse_args()

    api_key = os.getenv("OPENROUTER_API_KEY") or getpass.getpass("OpenRouter API key (hidden): ").strip()
    if not api_key:
        print("No API key provided.", file=sys.stderr)
        return 2

    try:
        if not args.skip_key_check:
            info = request_json(f"{BASE_URL}/key", api_key)
            data = info.get("data", info)
            print("[OK] API key authenticated.")
            for label, key in (("Label", "label"), ("Limit", "limit"), ("Usage", "usage"), ("Rate limit", "rate_limit")):
                if data.get(key) is not None:
                    print(f"{label}: {data[key]}")

        result = request_json(
            f"{BASE_URL}/chat/completions",
            api_key,
            "POST",
            {
                "model": args.model,
                "messages": [
                    {"role": "system", "content": "You are a concise support triage assistant. Reply exactly as requested."},
                    {"role": "user", "content": "Reply exactly: OpenRouter connection successful."},
                ],
                "temperature": 0,
                "max_tokens": 40,
            },
        )
        choices = result.get("choices") or []
        content = choices[0].get("message", {}).get("content") if choices else None
        if not content:
            raise RuntimeError(f"No message content in response: {json.dumps(result)[:1000]}")
        print("\n[OK] Chat completion succeeded.")
        print(f"Model: {result.get('model', args.model)}")
        print(f"Response: {content}")
        if result.get("usage"):
            print(f"Token usage: {json.dumps(result['usage'])}")
        return 0
    except (RuntimeError, json.JSONDecodeError) as exc:
        print(f"[FAILED] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
