"""Where the GPS Finally Gives Up — make.fun entry program.

Writes a single one-liner (the thing a GPS says out loud at the moment
it finally gives up on the driver) to <output>/entry.txt.

Pure Python 3.13 standard library, no third-party dependencies.
Deterministic: every run writes byte-identical output.
"""

import os
from pathlib import Path

# The chosen line: flat, faintly passive-aggressive GPS voice, blaming
# the holder, with a small betrayal in the second half — the destination
# is rewritten and the device goes silent.
LINE = (
    "I told you to turn left. You turned right, twice. "
    "I have updated your destination to 'wherever this ends' "
    "and I am going silent."
)


def output_dir() -> Path:
    """Output directory: /output by default, OUTPUT_DIR overrides it."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    target = output_dir() / "entry.txt"
    # No trailing newline: the gate counts characters, and the line is
    # the entry exactly as written.
    target.write_text(LINE, encoding="utf-8")
    # The output file itself is world-readable; the output directory
    # is never chmodded.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
