#!/usr/bin/env python3
"""POST a synthetic ticket JSON file to the n8n support webhook."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="Full n8n test or production webhook URL")
    parser.add_argument("--ticket", required=True, type=Path, help="Path to a JSON ticket payload")
    args = parser.parse_args()

    try:
        payload = json.loads(args.ticket.read_text(encoding="utf-8"))
        request = urllib.request.Request(
            args.url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=90) as response:
            text = response.read().decode("utf-8", errors="replace")
            print(f"HTTP {response.status}")
            try:
                print(json.dumps(json.loads(text), indent=2, ensure_ascii=False))
            except json.JSONDecodeError:
                print(text)
        return 0
    except FileNotFoundError:
        print(f"Ticket file not found: {args.ticket}", file=sys.stderr)
    except json.JSONDecodeError as exc:
        print(f"Ticket JSON is invalid: {exc}", file=sys.stderr)
    except urllib.error.HTTPError as exc:
        print(f"Webhook returned HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')[:1200]}", file=sys.stderr)
    except urllib.error.URLError as exc:
        print(f"Could not reach n8n webhook: {exc.reason}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
