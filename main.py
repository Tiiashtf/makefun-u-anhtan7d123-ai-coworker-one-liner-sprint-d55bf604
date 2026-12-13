"""Write the entry one-liner to /output/entry.txt."""

import os

LINE = (
    "My AI coworker never takes PTO, but every update "
    "it comes back from Bali having found itself."
)


def main() -> None:
    # The gate accepts 1-120 characters on a single line; guard both so a
    # future edit to LINE cannot silently produce an invalid entry.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
