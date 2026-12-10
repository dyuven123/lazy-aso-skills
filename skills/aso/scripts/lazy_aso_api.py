#!/usr/bin/env python3
"""Query the Lazy ASO data API: search demand and top-10 chance.

Usage:
  lazy_aso_api.py keyword "sky map" --country us
  lazy_aso_api.py doors --country us [--min-demand 30] [--limit 20]

Reads the key from the environment variable LAZY_ASO_KEY. A free key:
https://lazyaso.com/key . Python 3 standard library only.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://data.lazyaso.com/v1"
NO_KEY = "No valid LAZY_ASO_KEY. A free key is at https://lazyaso.com/key (then: export LAZY_ASO_KEY=...)."


def call(path, params, key):
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    req = urllib.request.Request(
        f"{BASE}{path}?{query}",
        headers={"Authorization": f"Bearer {key}", "Accept": "application/json", "User-Agent": "lazy-aso-skills"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.headers, resp.read()
    except urllib.error.HTTPError as err:
        return err.code, err.headers, err.read()
    except (urllib.error.URLError, TimeoutError, OSError) as err:
        print(f"Could not reach {BASE}: {getattr(err, 'reason', err)}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Lazy ASO data API client")
    sub = parser.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("keyword", help="demand, call and top-10 chance for one search")
    k.add_argument("term")
    k.add_argument("--country", default="us")
    d = sub.add_parser("doors", help="searches whose name is still free, best first")
    d.add_argument("--country", default="us")
    d.add_argument("--min-demand", type=int, default=None)
    d.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()

    key = os.environ.get("LAZY_ASO_KEY", "").strip()
    if not key:
        print(NO_KEY, file=sys.stderr)
        sys.exit(2)

    cc = args.country.upper()
    if args.cmd == "keyword":
        status, headers, body = call("/keyword", {"cc": cc, "term": args.term}, key)
    else:
        status, headers, body = call("/doors", {"cc": cc, "min_demand": args.min_demand, "limit": args.limit}, key)

    if status == 401:
        print(NO_KEY, file=sys.stderr)
        sys.exit(2)
    if status == 429:
        limit = headers.get("X-RateLimit-Limit", "?")
        reset = headers.get("X-RateLimit-Reset") or headers.get("Retry-After") or "unknown"
        print(f"Rate limit reached: {limit} requests a day. Resets: {reset}.", file=sys.stderr)
        sys.exit(3)
    if status != 200:
        print(f"API answered HTTP {status}: {body.decode('utf-8', 'replace')[:200]}", file=sys.stderr)
        sys.exit(1)

    try:
        data = json.loads(body)
    except ValueError:
        print("API returned a non-JSON answer.", file=sys.stderr)
        sys.exit(1)
    remaining = headers.get("X-RateLimit-Remaining")
    if remaining is not None and isinstance(data, dict):
        data["remaining_today"] = int(remaining) if remaining.isdigit() else remaining
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
