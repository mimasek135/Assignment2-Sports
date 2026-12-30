from task3 import read_records


def calculate_average(total, count):
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


if __name__ == "__main__":
    records = read_records()
    total = sum(match["value"] for match in records)
    print("Average points:", calculate_average(total, len(records)))
    print("Empty dataset:", calculate_average(0, 0))
