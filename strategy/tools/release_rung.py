#!/usr/bin/env python3
"""AI/product release-rung recording gate (hard rule 2026-11-10, RETRO-20261211-2210).

The hard recording rule says a release-date rung's est_prob is the ladder mid
unless the note cites a primary source giving a date or showing the launch
LIVE. Negative checks ("openai.com/news has no post yet") do not count. The
Astra 6.3 family (Dec 10-11) broke the rule on 3 of 4 rows anyway, each one
citing a URL for an ABSENCE, family dBrier +0.85. This tool makes the check
mechanical: est only leaves the mid when --primary is given with an http URL
and a positive finding kind.

Usage:
  python3 strategy/tools/release_rung.py --mid 0.635 --raw 0.17
  python3 strategy/tools/release_rung.py --mid 0.40 --raw 0.95 \
      --primary https://openai.com/index/... --finding live
Prints the est_prob to record and the note fragment.
"""
import argparse
import sys

POSITIVE = ("live", "official-date", "named-exec-date")


def gate(mid: float, raw: float, primary: str | None, finding: str | None) -> tuple[float, str]:
    if primary and primary.startswith("http") and finding in POSITIVE:
        return raw, f"primary:{finding} {primary} est {raw:.2f} (mid {mid:.2f})"
    return round(mid, 2), f"est=mid {mid:.2f} (release-rung hard rule); shade: {raw:.2f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mid", type=float, required=True)
    ap.add_argument("--raw", type=float, required=True, help="my own read before the gate")
    ap.add_argument("--primary", help="URL of the POSITIVE primary source")
    ap.add_argument("--finding", choices=POSITIVE)
    a = ap.parse_args()
    if a.primary and a.finding is None:
        print("--primary needs --finding live|official-date|named-exec-date; "
              "a page showing no launch yet is not a finding", file=sys.stderr)
    est, note = gate(a.mid, a.raw, a.primary, a.finding)
    print(f"est_prob {est:.2f}")
    print(f"note: {note}")


if __name__ == "__main__":
    main()
