"""Christmas Day 2026 Bitcoin call.

Writes a short, evidence-led BTC outlook to /output/entry.txt:
where BTC stands now, the drivers that matter into Christmas,
and one headline price call with a range and a stated confidence.
"""

import os

FORECAST = (
    "Bitcoin trades near $48,300 on 7 December, up 10% in a day after "
    "sliding to $40,953 over the weekend, its lowest since January 2024, "
    "in a week down 23% - the worst since June 2022. The rebound came as "
    "AI developers eased fears that quantum computing threatens "
    "encryption, and $498m of positions were liquidated in 24 hours, 60% "
    "of them shorts. Into Christmas, three drivers matter: spot ETF "
    "flows, still in outflow after weeks of selling; the Fed's December "
    "decision, the macro swing factor; and positioning, now reset after "
    "the flush. Halving supply is a slow tailwind, not a December driver. "
    "Call: $52,000 on Christmas Day, range $46,000-$58,000, confidence "
    "55%. Wrong if ETF outflows pass $1bn in a week or BTC loses "
    "$43,000 - then $38,000 is in play."
)


def main() -> None:
    if not 1 <= len(FORECAST) <= 800:
        raise ValueError(f"entry must be 1-800 chars, got {len(FORECAST)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORECAST)
    print(path)


if __name__ == "__main__":
    main()
