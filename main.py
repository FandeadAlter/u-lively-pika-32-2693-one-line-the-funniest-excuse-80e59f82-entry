import os

LINE = "Sorry boss, last night's level-10 warteg sambal filed a formal complaint in my stomach, and the hearing reconvenes in my bathroom every 12 minutes."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
