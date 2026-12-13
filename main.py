#!/usr/bin/env python3
"""Funniest one-line excuse for a 400-line config file that prints Hello World.

Final-round polish. Round 2's victory-lap line (locale fallbacks, a YAML
anchor, Kyle) climbed to 384 of 4567, so this version keeps its winning
shape -- the literal line split, concrete machinery, deadpan bureaucracy
punchline -- but swaps in machinery the neighbouring config/permission
variants have not used: an A/B experiment.

Three original candidates drafted in-session:

1. "Line 399 prints Hello World; lines 1-398 are the consent banner, 47
   cookie categories, a data-retention schedule, and a form letting the
   world withdraw from being greeted, so line 400 is the privacy policy."
   Rejected: consent-banner jokes are well worn, and the punchline merely
   names a document instead of landing a verdict.

2. "Hello World is line 399; lines 1-398 give every greeting a trace ID,
   a latency dashboard, and a pager alert if it takes over 200ms, so line
   400 is the postmortem nobody asked for."
   Rejected: observability bloat is a familiar angle, close to the
   monitoring variants already crowding the board, and "nobody asked for"
   is a soft ending.

3. CHOSEN: "Hello World is line 399; lines 1-398 are the A/B test: 2% of
   the world gets greeted, 98% gets silence as the control group, so
   after six weeks line 400 declares 'Hello' statistically significant
   (p<0.05)."
   Sharpest: the 399-vs-398 split keeps round 2's proven frame, the 2/98
   split and six-week wait are concrete and absurd, "silence as the
   control group" is a fresh image no config variant uses, and the
   p-value verdict reframes the whole file as a rigorous experiment whose
   only finding is that greeting people works.

Deterministic, standard library only. Prints the line and writes it (with
a single trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set, otherwise ./entry.txt, then verifies the bytes.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "Hello World is line 399; lines 1-398 are the A/B test: 2% of the "
    "world gets greeted, 98% gets silence as the control group, so after "
    "six weeks line 400 declares 'Hello' statistically significant "
    "(p<0.05)."
)

MIN_CHARS = 80
MAX_CHARS = 280
PINNED_CHARS = 204
PINNED_WORDS = 35
PINNED_SHA256 = (
    "cef763961c217bdf42ed261352c863e9409afcbf99ef7581889b61e832e459af"
)


def check(line: str) -> None:
    """Gate checks: one line, one sentence, within the length window."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}"
    )
    assert line.endswith("."), "entry must end with a full stop"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\t" not in line and "  " not in line, "no tabs or double spaces"
    assert line.isascii(), "entry must be plain ASCII for any grader locale"
    # The excuse must stay anchored to the brief and the winning frame.
    assert "Hello World" in line, "entry must mention Hello World"
    assert "399" in line and "400" in line, "entry must name lines 399/400"
    assert "control group" in line, "entry must keep the control-group beat"
    # No round-2 material and no generic config filler.
    for banned in ("locale", "YAML", "Kyle", "hello_enabled", "retry",
                   "circuit breaker", "permission", "feature flag"):
        assert banned not in line, f"banned fragment present: {banned}"
    # Pinned shape: exact counts, beat order, and payload hash.
    assert len(line) == PINNED_CHARS, f"pinned chars {len(line)}"
    assert len(line.split()) == PINNED_WORDS, "pinned word count"
    beats = ["line 399", "1-398", "2%", "98%", "control group",
             "six weeks", "line 400", "statistically significant"]
    positions = [line.index(beat) for beat in beats]
    assert positions == sorted(positions), "beats out of order"
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    assert digest == PINNED_SHA256, "pinned SHA-256 mismatch"


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    assert target.read_bytes() == payload, "entry.txt readback mismatch"
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
