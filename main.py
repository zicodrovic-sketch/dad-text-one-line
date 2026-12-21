"""Dad-text one-liner entry.

Writes exactly one validated line to /output/entry.txt (or $OUTPUT_PATH
when set, for local testing). Validation fails loudly on a blank,
padded, multi-line, or over-length entry so a malformed submission
can never slip through silently.
"""

import os
from pathlib import Path

ENTRY = "Basement light's on. I can see it from the driveway, where I apparently raised you."


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
