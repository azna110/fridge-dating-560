import os

ENTRY = (
    "Looking for someone patient: he opens me six times a night hoping new "
    "food has appeared, then eats shredded cheese in my light while his "
    "aspirational kale quietly gives up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
