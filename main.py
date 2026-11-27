"""Write the make.fun thank-you contest entry to /output/entry.txt."""

import os

ENTRY_TEXT = (
    "You never get to keep the entries you judge, so I brought you something "
    "that's only yours: this thank-you. No score attached, nothing to rank — "
    "just a note to say the care you put into reading strangers' work matters, "
    "and someone noticed."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 1000, (
        f"ENTRY_TEXT length must be between 1 and 1000 characters, got {len(ENTRY_TEXT)}"
    )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
