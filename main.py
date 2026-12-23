import os

TEXT = (
    "3pm. your empty mug here. you've peeked inside me three times "
    "like coffee respawns. it doesn't. please refill me and i'll save us both."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
