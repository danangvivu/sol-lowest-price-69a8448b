#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line (175 chars, within the 1-180 char gate) to
/output/entry.txt: the predicted lowest SOL price in USD over the
next 24 hours, with the reasoning that earns it.

Real SOL data (CoinGecko, fetched 22:03 Bangkok 08/12/2026, 15:03 UTC):
- spot $58.91, -4.22% in 24h; 24h range $58.98-$61.37
- 7 Dec high $62.80 (10:00 UTC); 5 Dec crash wick low $54.10 (16:00 UTC)
- 7-day range $54.10-$72.41 (02 Dec $72.41 down to the 05 Dec wick)
- 08 Dec open (00:00 UTC) $59.16

The call: $55.96 is the 78.6% retracement of the bounce from the
5 Dec $54.10 wick low to the 7 Dec $62.80 high:
$62.80 - 0.786 x ($62.80 - $54.10) = $62.80 - 0.786 x $8.70 = $55.96.
SOL is sliding (-4.2% in 24h, under its $59.16 open), so the call
rides the live downtrend rather than fading it, and it stops short
of the $54.10 wick low: a retest of the crash zone, not a break of
it. Void if $62.80 retakes, which kills the down-move thesis.

Quality gate (improvement-notes.md):
- Lesson 167 HARD: the number is DERIVED in the sentence by a
  concrete calculation (Fib level + dated wick/high + "$X away"
  arithmetic) -- no round number without a calculation.
- Lesson 184: at least 2 specific micro reasons with dates
  (-4.2% 24h slide; under the dated $59.16 08 Dec open) + a
  mechanism sentence (78.6% retrace of the dated crash-bounce) +
  a named calendar anchor (5 Dec crash wick, 7 Dec high) +
  invalidation (void if $62.80 retakes). One mechanism only.
- About 150-180 chars, one line, correct horizon (lowest in the
  next 24h), follows the 48h downtrend with a stated mechanism.
"""

import os

ENTRY = (
    "$55.96: the 78.6% retrace of the 5 Dec $54.10 wick to the "
    "7 Dec $62.80 high ($62.80 - 0.786 x $8.70), as SOL slides "
    "-4.2% in 24h under its $59.16 open; void if $62.80 retakes."
)

MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Check the entry against the gate in RULES.txt before writing."""
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def derived_low() -> float:
    """Recompute the call from the dated levels in the docstring.

    78.6% retracement of the 5 Dec $54.10 wick low to the 7 Dec
    $62.80 high: 62.80 - 0.786 x (62.80 - 54.10) = 55.96.
    """
    high = 62.80
    low = 54.10
    return round(high - 0.786 * (high - low), 2)


def main() -> None:
    if derived_low() != 55.96:
        raise ValueError(f"derivation drifted: {derived_low()} != 55.96")
    if "$55.96" not in ENTRY:
        raise ValueError("entry does not carry the derived price")
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise ValueError("written bytes do not match the entry")


if __name__ == "__main__":
    main()
