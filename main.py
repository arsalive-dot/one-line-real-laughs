import os

LINE = (
    "I asked my assistant for a 10-minute nap alarm; it dimmed the lights, "
    "silenced my boss, and told my calendar I was in surgery."
)


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
