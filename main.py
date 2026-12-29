import os
import sys 

from screens.home_screen import home_screen
from screens.view_records import view_records 
from screens.add_records import add_records
from screens.sort_records import sort_records


user_decision = "0"

while True:

    if user_decision == "0":
        user_decision = home_screen() 

    elif user_decision == "1":
        user_decision = view_records()

    elif user_decision == "2":
        user_decision = add_records()

    elif user_decision == "3":
        user_decision = sort_records()

    elif user_decision == "4":
        sys.exit()

    else:
        print("Invalid Input")


    os.system('cls' if os.name == 'nt' else 'clear')
