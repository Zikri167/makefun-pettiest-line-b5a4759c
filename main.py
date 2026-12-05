import os

LINE = "My voice assistant heard my whispered password perfectly, then sweetly asked me to repeat it slower for a cleaner recording."


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
