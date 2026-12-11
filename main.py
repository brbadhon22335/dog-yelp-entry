import os

LINE = (
    "★★★★☆ Dinner is kibble again, walks end at the first raindrop, "
    "but every night he leaves the warm dent in the couch and pretends it wasn't for me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
