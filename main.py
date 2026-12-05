import os

LINE = "My watch chirped 'Time to stand!' at Grandpa's funeral, then logged my sobbing as a 14-minute 'Other Workout'."


def validate(text):
    if not (1 <= len(text) <= 140):
        raise ValueError(f"line length {len(text)} out of range 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
