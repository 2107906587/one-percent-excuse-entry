import os

ENTRY = "I didn't run out of battery at 1% — I ran out of reasons to pretend your 'quick five-minute task' ends in five minutes."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
