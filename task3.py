def read_records():
    with open("records.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    records = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        name, category, status, value, code = line.split(";")
        records.append({
            "name": name,
            "category": category,
            "status": status,
            "value": int(value),
            "code": code
        })
    return records


if __name__ == "__main__":
    records = read_records()
    print(records)
