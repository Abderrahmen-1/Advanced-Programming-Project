
from Project.MathematicalApps import * 
from Project.Games import * 
from Project.EveryDayApps import * 


def show_title(text):
    """Display a title inside a frame."""
    print()
    print("=" * 40)
    print(f"{text:^40}")          # ^40 : centre le texte sur 40 caracteres
    print("=" * 40)


def pause():
    """Wait for the user before going back to the menu."""
    input("\nPress Enter to go back to the menu...")


def math_menu():
    """Menu of the Mathematical Applications category."""
    choice = -1
    while choice != 0:
        print("------------------------- MATHEMATICAL APPLICATIONS --------------------------- ")
        while True:
            try:
                choice = int(input(f" 0- exit   /   1- Multiplication Table   /   2- Number of Days Converter  :  "))
                if not 0 <= choice <= 2 :
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid value please choice a value from [1 - 2]  : ")

        if choice == 1:
            multiplication_table()
            pause()
        elif choice == 2:
            days_converter()
            pause()
        elif choice == 0 :
            break 


def games_menu():
    """Menu of the Games and Entertainment category."""
    choice = -1
    while choice != 0:
        print("------------------------- GAMES AND ENTERTAINMENT -------------------------------- ")
        while True:
            try:
                choice = int(input(f" 0- Exit   /   1- Number Guessing Game   /   2- Quiz Game  :  "))
                if not 0 <= choice <= 2 :
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid value please choice a value from [1 - 2]  : ")

        if choice == 1:
            number_guessing_game()
            pause()
        elif choice == 2:
            quiz_game()
            pause()
        elif choice == 0 :
            break


def everyday_menu():
    """Menu of the Everyday Applications category."""
    choice = -1
    while choice != 0:
        print("------------------------ EVERYDAY APPLICATIONS ------------------------------------- ")
        while True:
            try:
                choice = int(input(f" 0- Exit   /    1- Restaurant Ordering System   /   2- Parking Fee Calculator  :  "))
                if not 0 <= choice <= 2 :
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid value please choice a value from [1 - 2]  : ")
        
        if choice == 1:
            restaurant_ordering()
            pause()
        elif choice == 2:
            parking_fee()
            pause()
        elif choice == 0 :
            break


while True:
    while True:
        try :
            show_title("PYTHON MINI-PROJECT - MAIN MENU")
            print("  1. Mathematical Applications")
            print("  2. Games and Entertainment")
            print("  3. Everyday Applications")
            print("  0. Quit")
            choice = int(input("Choose a category (0 - 3): "))
            if not 0 <= choice <= 3 :
                raise ValueError
            break 
        except (ValueError, TypeError):
            print("Invaid value please insert a value between ( 0 - 3 ) : ")

    if choice == 1:
        math_menu()
    elif choice == 2:
        games_menu()
    elif choice == 3:
        everyday_menu()
    else :
        break 

print("\nGoodbye!")




