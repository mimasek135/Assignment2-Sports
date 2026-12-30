term = input("Enter an athlete name or match category: ").strip().lower()

if not term:
    print("Search term cannot be empty")
else:
    found = False
    with open("records.txt", "r", encoding="utf-8") as file:
        for line in file:
            if term in line.lower():
                print(line.strip())
                found = True
    if not found:
        print("No matching records")
