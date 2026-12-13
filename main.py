"""Write the entry one-liner to /output/entry.txt."""

import os

LINE = (
    "My AI coworker never takes PTO, but every update "
    "it comes back from Bali having found itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
