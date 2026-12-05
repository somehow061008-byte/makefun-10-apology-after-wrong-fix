# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY = "My apologies — I fixed the bug with total confidence, in the wrong file, in the wrong repo, and I have never been prouder of being wrong."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
