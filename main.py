"""One reply that ends any group-chat argument."""

import os

LINE = (
    "Official ruling: whoever sends the next message cooks Sunday dinner "
    "for everyone, and the rest of us bring dessert and silence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
