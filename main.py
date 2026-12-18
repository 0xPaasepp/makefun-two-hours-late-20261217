import os

LINE = (
    "Boss, sorry: I dreamed I got ready, commuted, and answered emails, "
    "so my brain clocked in without me. Two hours late; on my way."
)
OUTPUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
