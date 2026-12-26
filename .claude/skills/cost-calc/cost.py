#!/usr/bin/env python3
"""Estimate Kolbo credits for a shot plan before spending, and compare plans.

Plan file: one line per item, '#' comments allowed:
  label | model | seconds | resolution | takes
  label | flat-item | count
Examples:
  Shot 1 hook        | seedance-2-5 | 8  | 480p-draft | 1
  Shot 2-3 chase     | seedance-2-5 | 10 | 480p-draft | 2
  Ending             | magi-2       | 4  | 1080p      | 1
  SFX                | elevenlabs-sfx | 8
  VO lines           | tts-eleven-v4  | 6

Usage:
  python3 cost.py plan.txt [--balance 2035] [--retake 0.3] [--compare magi-2:1080p]
  python3 cost.py --list            show the price table
"""
import argparse
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_prices():
    with open(os.path.join(HERE, "prices.json"), encoding="utf-8") as f:
        return json.load(f)


def billed_seconds(s):
    """Kolbo snaps encoder padding within 0.15 s to the integer and rounds larger fractions up."""
    fl = math.floor(s)
    return fl if s - fl <= 0.15 else math.ceil(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--balance", type=float, help="current credit balance (check_credits)")
    ap.add_argument("--retake", type=float, default=0.0,
                    help="reserve for regenerations as a share of video cost (0.3 = +30%%)")
    ap.add_argument("--compare", action="append", default=[],
                    help="also price every video line with MODEL:RES, e.g. magi-2:1080p")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    P = load_prices()
    V, F = P["video_per_second"], P["flat"]

    if a.list or not a.plan:
        print(P["_checked"])
        for m, r in V.items():
            print(f"  {m:24s} " + "  ".join(f"{k} {v}/s" for k, v in r.items()))
        for m, c in F.items():
            print(f"  {m:24s} {c} each")
        return

    rows, video_items, missing = [], [], []
    for n, line in enumerate(open(a.plan, encoding="utf-8"), 1):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split("|")]
        label, model = parts[0], parts[1]
        if model in F:
            count = float(parts[2]) if len(parts) > 2 else 1
            rows.append((label, model, f"{count:g} x {F[model]}", F[model] * count))
        elif model in V:
            sec = float(parts[2])
            res = parts[3] if len(parts) > 3 else next(iter(V[model]))
            takes = float(parts[4]) if len(parts) > 4 else 1
            if res not in V[model]:
                missing.append(f"line {n}: {model} has no price for {res} (known: {', '.join(V[model])})")
                continue
            bs = billed_seconds(sec)
            cost = V[model][res] * bs * takes
            rows.append((label, f"{model} {res}", f"{bs}s x {V[model][res]} x {takes:g}", cost))
            video_items.append((bs, takes))
        else:
            missing.append(f"line {n}: unknown model '{model}' - add it to prices.json from list_models")

    total = sum(r[3] for r in rows)
    video = sum(r[3] for r in rows if "s x" in r[2])
    reserve = video * a.retake
    w = max([len(r[0]) for r in rows] + [10])
    print(f"| {'Item':{w}s} | Model | Calc | Credits |")
    print(f"|{'-' * (w + 2)}|---|---|---|")
    for label, model, calc, cost in rows:
        print(f"| {label:{w}s} | {model} | {calc} | {cost:,.0f} |")
    print(f"\nTotal: {total:,.0f} credits"
          + (f"  (+ retake reserve {reserve:,.0f} = {total + reserve:,.0f})" if reserve else ""))
    if a.balance is not None:
        left = a.balance - total - reserve
        print(f"Balance {a.balance:,.0f} -> after: {left:,.0f}" + ("   ⚠ NOT ENOUGH" if left < 0 else ""))
    for c in a.compare:
        m, r = c.split(":")
        if m not in V or r not in V[m]:
            print(f"compare: unknown {c}")
            continue
        alt = sum(V[m][r] * s * t for s, t in video_items) + (total - video)
        print(f"If every video line used {m} {r}: {alt:,.0f} credits ({alt - total:+,.0f})")
    for x in missing:
        print("! " + x, file=sys.stderr)


if __name__ == "__main__":
    main()
