import os

keep_running = True 

homescreen_text = """
========================================
       PERSONAL COLLECTION MANAGER
========================================

 MAIN MENU

 1. View collections
 2. Add collection
 3. Add item
 4. Search
 5. Edit item
 6. Delete item
 7. Statistics
 8. Exit

========================================
"""

user_decision = "0"

while keep_running:

    if user_decision == "0":
        print(homescreen_text)

    elif user_decision == "1":
        print("Decision 1")

    elif user_decision == "1":
        print("Decision 2")

    elif user_decision == "1":
        print("Decision 3")

    elif user_decision == "1":
        print("Decision 4")

    elif user_decision == "1":
        print("Decision 5")

    elif user_decision == "1":
        print("Decision 6")

    elif user_decision == "1":
        print("Decision 7")

    else:
        print("Invalid Input")

    user_decision = input("Selection: ")

    os.system('cls' if os.name == 'nt' else 'clear')
