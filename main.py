import os

LINE = "Formula: '[Number] [result] for [peer company] - steal the playbook, [Name]?' "
LINE += "Example: '31% more demos for a Series B rival - steal the playbook, Ana?'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
