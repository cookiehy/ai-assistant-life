"""Write one original line about daily life with an AI assistant."""

import os

LINE = (
    "My AI assistant reminds me to drink water, call Mom, and pay rent; "
    "at this point I'm not its user, I'm its least reliable employee."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
