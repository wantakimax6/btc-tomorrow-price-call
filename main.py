#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two sentence BTC call for tomorrow (9 December 2026) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

The call is a single committed thesis, grounded in live market data checked
on 8 December 2026 ~07:40 WIB (CoinGecko): BTC spot $47,090, +1.16% over 24h,
24h range $45,875-$48,653. Context: BTC crashed from ~$59,600 on 1 Dec to
$40,900 on 5-6 Dec on the post-quantum cryptography scare, then bounced 8%+
after Anthropic/OpenAI clarified on 5 Dec that the flaws pose no immediate
threat. The Fed announces its December rate decision on 9 Dec (19:00 UTC):
a 25bp hike to 4.00-4.25% is ~100% priced in, so the market-moving part is
the 2027 dot-plot guidance.

Thesis: with the hike fully priced, a soft 2027 dot plot crushes event
volatility and forces shorts to cover through the $48,767 Monday high,
squeezing BTC toward the $51,000 round number. The call dies on a daily
close below $46,390, the weekly close.
"""

import os
import re
import sys
from pathlib import Path

# --- The call, as priced on 8 Dec 2026 -------------------------------------
# Reference levels (USD, CoinGecko spot, 8 Dec 2026 ~07:40 WIB):
REFERENCE_PRICE = 47_090        # BTC spot at build time
DAY_LOW = 45_875                # 24h low
MONDAY_HIGH = 48_767            # 7 Dec high: the level shorts must defend
WEEKLY_CLOSE = 46_390           # invalidation: lose this and the bounce fails
TARGET_PRICE = 51_000           # squeeze target: round number above the highs

DIRECTION = "long"
CATALYST = (
    "the Dec 9 FOMC lands its fully priced 25bp hike with a soft 2027 "
    "dot plot, crushing event vol and forcing shorts to cover through "
    f"the ${MONDAY_HIGH:,} Monday high"
)

MIN_CHARS = 1
MAX_CHARS = 400  # the sealed scorer's gate for /output/entry.txt


def build_call() -> str:
    """Assemble the two-sentence call from the priced levels above."""
    sentence_one = (
        f"Tomorrow BTC squeezes to ${TARGET_PRICE:,} as {CATALYST}."
    )
    sentence_two = (
        f"The call is dead on a daily close below ${WEEKLY_CLOSE:,}, "
        "the weekly close."
    )
    return f"{sentence_one} {sentence_two}"


def sentence_count(text: str) -> int:
    """Count sentences by terminal punctuation, ignoring decimals."""
    stripped = re.sub(r"\d\.\d", "", text)
    return len(re.findall(r"[.!?](?:\s|$)", stripped))


def validate_call(text: str) -> list[str]:
    """Check the call against the competition gate and judging brief."""
    problems: list[str] = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            f"length {len(text)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not text.strip():
        problems.append("call is blank")
    if sentence_count(text) not in (1, 2):
        problems.append(
            f"{sentence_count(text)} sentences, expected one or two"
        )
    for required in ("BTC", "Tomorrow", f"${TARGET_PRICE:,}",
                     f"${WEEKLY_CLOSE:,}"):
        if required not in text:
            problems.append(f"missing required element: {required!r}")
    if "FOMC" not in text:
        problems.append("missing the catalyst (FOMC)")
    return problems


def resolve_output_dir() -> Path:
    """Grader output dir: $MAKEFUN_OUTPUT_DIR, else /output (never the repo)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    call = build_call()
    problems = validate_call(call)
    if problems:
        for problem in problems:
            print(f"INVALID CALL: {problem}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(call.encode("utf-8"))
    # Byte-level round trip: read the raw bytes back and demand they
    # match the call's UTF-8 encoding exactly, so a BOM, a translated
    # newline or a re-encoding slip can never reach the judge unnoticed.
    if out_path.read_bytes() != call.encode("utf-8"):
        print(f"INVALID CALL: {out_path} differs at the byte level",
              file=sys.stderr)
        return 1
    print(f"wrote {len(call)} chars to {out_path} (round-trip verified)")
    print(call)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
