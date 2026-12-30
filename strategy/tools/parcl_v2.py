"""Parcl resolver feed (pricefeed_v2) for Polymarket home-value markets.

The resolution pages (www.parcllabs.com/prediction-market-resolutions/<n>)
read /api/prediction-markets/price-feed-v2, NOT the older
api-app-service .../v1/price-feeds/history series, and the two diverge
(2026-12-30: Miami City 5352987 v1 555.09 vs v2 406.49; NYC 5372594 v1
~675 vs v2 446.88). Always quote and model brackets on v2.

Usage: python3 strategy/tools/parcl_v2.py <parcl_id> [start YYYY-MM-DD] [end]
Prints the last 10 points and the 2-day/5-day change quantiles.
"""
import json
import sys
import urllib.parse
import urllib.request


def series(pid, start="2020-01-01", end="2027-12-31"):
    q = urllib.parse.urlencode({"parclId": pid, "startDate": start, "endDate": end})
    req = urllib.request.Request(
        "https://www.parcllabs.com/api/prediction-markets/price-feed-v2?" + q,
        headers={"User-Agent": "Mozilla/5.0"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return [(r["date"], float(r["value"])) for r in d["series"][str(pid)]["data"]]


def main():
    pid = int(sys.argv[1])
    start = sys.argv[2] if len(sys.argv) > 2 else "2020-01-01"
    end = sys.argv[3] if len(sys.argv) > 3 else "2027-12-31"
    s = series(pid, start, end)
    print(pid, "points", len(s), s[0], s[-1])
    for d, v in s[-10:]:
        print(" ", d, v)
    v = [x for _, x in s]
    for h in (2, 5):
        ch = sorted(v[i + h] - v[i] for i in range(len(v) - h))
        if ch:
            qs = [ch[int(p * (len(ch) - 1))] for p in (0.01, 0.05, 0.5, 0.95, 0.99)]
            print(f"  {h}d change q01/q05/q50/q95/q99:", [round(x, 2) for x in qs])


if __name__ == "__main__":
    main()
