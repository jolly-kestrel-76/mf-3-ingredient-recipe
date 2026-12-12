#!/usr/bin/env python3
"""Write the one-line recipe entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "600g cabbage, 1 tbsp white miso, 30g butter: char 2cm wedges "
    "undisturbed 4 min/side in a ripping-hot dry pan, glaze with miso "
    "butter—silky, steakhouse-rich."
)


def validated_bytes(entry: str) -> bytes:
    """Return the exact UTF-8 bytes to write, rejecting invalid entries."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip() or entry != entry.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    # Strict encoding rejects lone surrogates; no trailing newline is added.
    return entry.encode("utf-8", errors="strict")


def main() -> None:
    data = validated_bytes(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file and rename, so a reader never sees a
    # partially written entry; the final bytes are exactly `data`.
    tmp = output.with_name(output.name + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(output)


if __name__ == "__main__":
    main()
