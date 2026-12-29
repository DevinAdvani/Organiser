import csv



def view_records():
    with open("records.csv", "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:
            print(row)

    input("Press Enter to go back?")
    return "0"