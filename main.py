"""One Bold Line: Crypto x AI — a single falsifiable prediction for 2027.

The program writes exactly one line to /output/entry.txt. The line is the
whole entry: by December 2027, agents settling compute and data bills with
each other in stablecoins will out-transact every human on-chain. It names
the payer (AI agents), the mechanism (stablecoin payments for compute and
data), the metric (on-chain transaction count) and the date — so in 2027
anyone can check whether it came true.
"""

from pathlib import Path

LINE = (
    "By December 2027, AI agents paying each other in stablecoins for compute "
    "and data will account for more on-chain transactions than all human "
    "users combined."
)


def check(line: str) -> None:
    """Hold the line to the gate: one line, 1-200 chars, not blank."""
    assert line == line.strip() and line, "line must be non-blank"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    line.encode("utf-8")


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
