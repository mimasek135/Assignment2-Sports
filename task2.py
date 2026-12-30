with open("records.txt", "r", encoding="utf-8") as file:
    number = 1
    for line in file:
        if line.strip():
            print(number, line.rstrip())
            number += 1
