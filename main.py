import os

EXCUSE = (
    "I sat down at 8 a.m. 'for one minute' still in my pajamas, and "
    "getting dressed now would admit today was just a nap with emails in between."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
