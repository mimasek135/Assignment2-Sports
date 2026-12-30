from task3 import read_records

records = read_records()
points = [match["value"] for match in records]

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("Sports Match Summary\n")
    file.write(f"Match appearances: {len(points)}\n")
    file.write(f"Total: {sum(points)} points\n")
    file.write(f"Minimum: {min(points)} points\n")
    file.write(f"Maximum: {max(points)} points\n")

with open("summary.txt", "r", encoding="utf-8") as file:
    print(file.read().rstrip())
