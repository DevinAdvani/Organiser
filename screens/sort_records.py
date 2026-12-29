import csv

def sort_records():
    filename = "records.csv"

    # 1. Read and reorder in memory
    with open(filename, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        sorted_rows = sorted(reader, key=lambda row: row["Artist"].lower())

    # 2. Reopen the same file in 'w' mode to overwrite it
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sorted_rows)

    input("Press Enter to go back?")
    return "0"