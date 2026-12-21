import os

ENTRY = (
    "AI stocks will beat Bitcoin over the next 12 months: Nvidia, TSMC and "
    "Broadcom get paid whoever wins the model race; Bitcoin only pays if "
    "the next buyer believes harder than you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
