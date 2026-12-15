"""Missed the 9 AM Call — one-line excuse."""

TEXT = (
    "Sorry — my calendar quietly rescheduled our 9 AM to 'in spirit,' "
    "and I only just caught it lying to both of us."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
