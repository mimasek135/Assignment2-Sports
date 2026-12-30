with open("records.txt", "r", encoding="utf-8") as file:
    text = file.read()

print("Sports Match Appearances")
print(text.rstrip())