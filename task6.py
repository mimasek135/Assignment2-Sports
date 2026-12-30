from pathlib import Path


def match_details(points):
    return {
        "name": input("Athlete name: ").strip(),
        "category": input("Category (league/friendly): ").strip().lower(),
        "status": input("Result (won/lost): ").strip().lower(),
        "value": points,
        "code": input("Match code (e.g. LEA-109): ").strip().upper()
    }


def append_record(match):
    text = ""
    if Path("records.txt").exists():
        with open("records.txt", "r", encoding="utf-8") as file:
            text = file.read()

    with open("records.txt", "a", encoding="utf-8") as file:
        if text and not text.endswith("\n"):
            file.write("\n")
        file.write(f"{match['name']};{match['category']};{match['status']};"
                   f"{match['value']};{match['code']}\n")


if __name__ == "__main__":
    score = int(input("Points scored: "))
    append_record(match_details(score))

    with open("records.txt", "r", encoding="utf-8") as file:
        print(file.read().rstrip())
