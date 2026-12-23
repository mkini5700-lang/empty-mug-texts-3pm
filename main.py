#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM to /output/entry.txt.

The line won a fourteen-variant internal blind head-to-head tournament
(see TOURNAMENT.md) and was then revised once: the winning draft only
implied the mug was empty ("since my last sip at 11:40"), so the final
line says "I'm empty" outright -- the judge's first criterion is that
the message plainly is an empty mug begging for a 3 PM refill -- and
drops the now-redundant words to stay tight. What survived untouched
is the voice and the payoff: a lowercase, slightly petty text that has
been left on read since 11:40, ending on the threat to tell the
kettle you only call when you want something.
"""

import os
from pathlib import Path

ENTRY = (
    "hello?? it's 3pm, I'm empty, and you've left me on read since "
    "11:40. refill me or I tell the kettle you only call when you "
    "want something."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-160 chars, one line, not only whitespace.

    Also rejects wrapping quotation marks and stray control characters,
    so the judge reads the mug's text exactly as written.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must be a single line with no control characters")
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotation marks")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    # ENTRY_OUTPUT exists only so the entry can be verified locally
    # against a temp file; the harness run uses the default path.
    output = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, 0o644)

    raw = output.read_bytes()
    if raw != (ENTRY + "\n").encode("utf-8"):
        raise RuntimeError("readback bytes do not match the entry line")
    validate(raw.decode("utf-8").rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {output} (mode 0644)")


if __name__ == "__main__":
    main()
