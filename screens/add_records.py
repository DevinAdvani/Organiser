import csv 


def add_records():
    column_names = ["Record Name", "Artist Name", "Album or Single"]

    output = []

    for i in range(0,len(column_names)):
        output.append(input(column_names[i] + ": "))


    with open("records.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(output)

    input("Press Enter to go back?")
    return "0"