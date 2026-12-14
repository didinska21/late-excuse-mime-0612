import os

ENTRY = "I got stuck in an elevator with a mime, and by the time we got out he'd taught me to be trapped more convincingly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
