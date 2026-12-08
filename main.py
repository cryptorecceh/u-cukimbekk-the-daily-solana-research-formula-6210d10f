"""The Daily Solana Research Formula.

A deterministic program that writes the daily Solana research formula
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python stdlib (os, sys only). No network, no randomness, no time
dependence: the output is the same on every run.
"""

import os
import sys

FORMULA = (
    "06:00 UTC daily loop + Helius webhooks live: Birdeye/Jupiter price "
    "(SOL/top-20, \u00b15%/1h, \u00b110%/24h, vol 3x 20d avg), Helius "
    "on-chain (whale >$1M, TVL \u00b115%, new pools), LunarCrush+X "
    "sentiment (mentions 2x 7d median, shift >0.3). GPT-4o scores 0-100; "
    "2 independent signals to act; webhooks fire instantly on whale "
    "\u2265$5M or SOL \u00b110%/1h. Telegram digest 07:00, Discord WATCH "
    "\u226570, PagerDuty URGENT \u226585. Redis dedup 4h/token+signal, max "
    "5/day, quiet 22:00-06:00 ex URGENT. Retry 3x backoff, 60s timeout, "
    "cache last-good, stale >15m flagged, $5/day cap; source down >30m "
    "pages PIPELINE DOWN."
)

MAX_CHARS = 600


def problems(text):
    """Return a list of validation problems for a candidate entry text."""
    issues = []
    if not isinstance(text, str):
        issues.append("not a string")
        return issues
    if len(text) == 0:
        issues.append("empty")
    if len(text) > MAX_CHARS:
        issues.append("too long: %d chars" % len(text))
    if text.strip() == "":
        issues.append("whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        issues.append("not utf-8 encodable")
    return issues


def output_path():
    """Return the path of entry.txt for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry():
    """Validate FORMULA and write it with no trailing newline."""
    issues = problems(FORMULA)
    if issues:
        raise SystemExit("invalid formula: " + "; ".join(issues))
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)
    return path


def check():
    """Print char/byte counts and confirm the entry is valid."""
    data = FORMULA.encode("utf-8")
    print("chars: %d" % len(FORMULA))
    print("bytes: %d" % len(data))
    issues = problems(FORMULA)
    if issues:
        print("CHECK FAILED: " + "; ".join(issues))
        return 1
    print("CHECK OK")
    return 0


def main(argv):
    if "--check" in argv[1:]:
        return check()
    path = write_entry()
    print(FORMULA)
    print("chars: %d" % len(FORMULA))
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
