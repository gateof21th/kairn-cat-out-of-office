import os

ENTRY = (
    "Auto-reply: my human is on vacation and bravely left me in charge. "
    "Your email has been sat on, marked read, and will be denied when they return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
