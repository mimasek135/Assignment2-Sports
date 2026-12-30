def show_file_summary(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print("File not found:", filename)
    else:
        lines = [line for line in text.splitlines() if line.strip()]
        print(f"{filename}: {len(lines)} nonempty lines, about {len(text.split())} words")


with open("training.txt", "w", encoding="utf-8") as file:
    file.write("Monday shooting practice\n")
    file.write("Friday friendly match\n")

for filename in ["records.txt", "missing_match.txt", "training.txt"]:
    show_file_summary(filename)
