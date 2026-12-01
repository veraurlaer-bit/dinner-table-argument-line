# Entry program for a make.fun one-line contest.
import os

LINE = "Cereal is soup, and breakfast is just the one meal where we all agree to eat cold soup and pretend it's different."


def main():
    path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
