import os

# One self-contained excuse: a slow, vivid obstacle plus a polite reason
# for not simply passing it, so the joke lands without any setup.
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
