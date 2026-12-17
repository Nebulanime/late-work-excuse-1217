"""Write the bounty entry to the coordinator's output path."""

import os


ENTRY_TEXT = "My alarm went off, I snoozed it, and we both agreed to lie about it."
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 140


def validate_entry(text: str) -> None:
    """Reject empty, multiline, or over-limit entries."""
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry must not exceed {MAX_LENGTH} characters")


def write_entry(text: str, output_path: str = OUTPUT_PATH) -> None:
    """Validate and write the entry exactly, without a trailing newline."""
    validate_entry(text)
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as output:
        output.write(text)


def main() -> None:
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
