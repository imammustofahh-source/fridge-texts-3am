import os

TEXT = (
    "3:07 a.m. — Mara, I watched you eat your sister's labelled cheesecake "
    "standing up. Biscuit was asleep on me. He is innocent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
