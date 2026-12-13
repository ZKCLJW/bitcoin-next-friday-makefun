"""Bitcoin Next Friday: One Number, One Reason.

Writes the single judged line to /output/entry.txt.
Spot grounding at authoring time (2026-12-13T00:04Z): BTC $47,622
(CoinGecko), after a two-week flush from about $59.6k to about $43k.
The call is a modest short-covering bounce into Friday, Dec 18, 2026,
still capped below the round $50k level sellers defended on the spike.
"""

from pathlib import Path

LINE = (
    "Bitcoin, Friday Dec 18: $49,850 \u2014 crowded shorts after a "
    "capitulation flush meet thin pre-Christmas liquidity, so spot "
    "bids force covering into the close."
)


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry length {len(LINE)} outside 1..160")
    if LINE.count("$") != 1 or "Friday Dec 18" not in LINE:
        raise ValueError("entry must carry one dollar figure and its date")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
