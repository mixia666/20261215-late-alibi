import os

LINE = (
    "Sorry I'm late — I got stuck behind a man walking his tortoise, "
    "and overtaking felt like a betrayal of the whole parade."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
