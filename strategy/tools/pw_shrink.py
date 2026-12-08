#!/usr/bin/env python3
"""PortWatch 0-published-days shrink (playbook rule, RETRO-20261208-1610).

When a PortWatch weekly/any-day/MA row has fewer than 3 published in-window
days, the book has beaten my feed-trend model on most family-weeks. The
recorded est_prob may move at most one-third of the raw model-to-mid gap away
from the mid. This tool does the arithmetic so the floor cannot be skipped
(5 of 11 Nov-30-week rows crossed it by hand, net dBrier +.67).

Usage: python3 strategy/tools/pw_shrink.py --raw 0.22 --mid 0.445 [--days 0]
Prints the note fragment and the est_prob to record.
"""
import argparse


def shrink(raw: float, mid: float, days: int = 0, frac: float = 1 / 3) -> float:
    if days >= 3:
        return raw
    return mid + (raw - mid) * frac


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=float, required=True)
    ap.add_argument("--mid", type=float, required=True)
    ap.add_argument("--days", type=int, default=0, help="published in-window days")
    a = ap.parse_args()
    est = shrink(a.raw, a.mid, a.days)
    if a.days >= 3:
        print(f"days {a.days} >= 3: no shrink, est {est:.3f}")
    else:
        print(f"raw {a.raw:.3f}, mid {a.mid:.3f}, floor {a.mid:.3f}"
              f"{'-' if a.raw < a.mid else '+'}({abs(a.mid - a.raw):.3f})/3 = {est:.3f}"
              f" -> est {round(est, 2):.2f}")


if __name__ == "__main__":
    main()
