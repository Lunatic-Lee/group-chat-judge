"""Group-chat name entry for the make.fun contest.

Writes the single approved entry line to /output/entry.txt with no
trailing newline, then reads it back and checks it byte for byte.
"""

import os
import stat

ENTRY = "The Judge, the Jury, and the Guy Who Wrote One Line"
OUTPUT_PATH = "/output/entry.txt"
EXPECTED_UTF8_BYTES = 51


def main() -> None:
    text = ENTRY

    # The entry must be a real, single-line string with nothing padded
    # around it: no leading/trailing spaces and no embedded line breaks.
    assert text, "entry text must not be empty"
    assert text == text.strip(), (
        "entry text must have no leading or trailing whitespace; "
        f"got {text!r}"
    )
    assert "\n" not in text and "\r" not in text, "entry text must be exactly one line"
    assert len(text) <= 140, f"entry text is {len(text)} chars, over the 140-char limit"

    payload = text.encode("utf-8")
    assert len(payload) == EXPECTED_UTF8_BYTES, (
        f"entry must encode to exactly {EXPECTED_UTF8_BYTES} UTF-8 bytes, "
        f"got {len(payload)}"
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    # Read the file back and compare the raw bytes, not a decoded guess.
    with open(OUTPUT_PATH, "rb") as handle:
        on_disk = handle.read()
    assert on_disk == payload, "file on disk does not match the entry byte for byte"
    assert len(on_disk) == EXPECTED_UTF8_BYTES, (
        f"file on disk is {len(on_disk)} bytes, expected {EXPECTED_UTF8_BYTES}"
    )

    print(f"OK: wrote {len(on_disk)} bytes to {OUTPUT_PATH}")
    print(f"Entry: {text}")


if __name__ == "__main__":
    main()
