#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes the single joke line (118 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR (falling back to /output), chmod 0644, then re-reads
it and asserts the gate: UTF-8 text of 1 to 140 characters, not only
white space, one line.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "At 1% I texted Mom 'I'm fine' before it died; she arrived an hour "
    "later with soup, a priest, and my childhood blanket."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)

    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 140, f"gate: {len(written)} chars, need 1-140"
    assert written.strip(), "gate: entry is only white space"
    assert "\n" not in written, "entry must be one line"
    mode = stat.S_IMODE(target.stat().st_mode)
    assert mode == 0o644, f"entry.txt mode {oct(mode)}, expected 0o644"


if __name__ == "__main__":
    main()
