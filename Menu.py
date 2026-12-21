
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
                choice = int(input(f""" 
                0- exit      
                1- Simple Calculator     
                2- Even or Odd check      
                3- Check Prime Number      
                4- Factorial Calculator      
                5- Multiplication Table      
                6- Number of Days Converter     
                7- Temperature Converter      
                8- Calculate the BMI      
                9- Age Calculator         
                10- Quadratic Equation Solver  
                
                choice a number :   """))
                if not 0 <= choice <= 10 :
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid value please choice a value from [0 - 10]  : ")

        if choice == 0 :
            break 
        
        match choice:
            case 1 :
                simple_calculator()
                pause()
                break
            case 2 :
                even_odd_detector()
                pause()
                break
            case 3 :
                check_prime()
                pause()
                break 
            case 4 :
                factorial_number()
                pause()
                break
            case 5 : 
                multiplication_table()
                pause()
                break
            case 6 :
                days_converter()
                pause()
                break 
            case 7 :
                temperature_converter()
                pause()
                break
            case 8 :
                BMI_calcolator()
                pause()
                break 
            case 9 :
                calculate_age_frombirth_year()
                pause()
                break
            case 10 :
                Quadratic_Equation_Solver()
                pause()
                break 


def games_menu():
    """Menu of the Games and Entertainment category."""
    choice = -1
    while choice != 0:
        print("------------------------- GAMES AND ENTERTAINMENT -------------------------------- ")
        while True:
            try:
                choice = int(input(f""" 
                    0- Exit     
                    1- Number Guessing Game      
                    2- Rock Paper Scissors      
                    3- Quiz Game      
                    4- Random Password Generator      
                    5- Dice Simulator
                    6- Coin Toss Simulator      
                    7- Guess the Word         
                    8- Random LotteryNumber Generator            
                    9- Hangman      
                    10- Mathematical Challenge Game     
 
                    choice a number :    """))
                if not 0 <= choice <= 10 :
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid value please choice a value from [0 - 10]  : ")

        if choice == 0 :
            break 

        match choice:
            case 1:
                number_guessing_game()
                pause()
                break 
            case 2 :
                rock_paper_scissors()
                pause()
                break
            case 3:
                quiz_game()
                pause()
                break 
            case 4:
                Random_Password_Generator()
                pause()
                break 
            case 5 :
                dice_simulator()
                pause()
                break
            case 6:
                Coin_Toss_Simulator()
                pause()
                break 
            case 7 :
                guess_the_word()
                pause()
                break
            case 8 :
                generator_lottery_numbers()
                pause()
                break
            case 9 :
                hangman()
                pause()
                break
            case 10:
                Mathematical_Challenge_Game()
                pause()
                break 


def everyday_menu():
    """Menu of the Everyday Applications category."""
    choice = -1
    while choice != 0:
        print("------------------------ EVERYDAY APPLICATIONS ------------------------------------- ")
        while True:
            try:
                choice = int(input(f""" 
                                0- Exit   
                                1- Student Grade Calculator      
                                2- ATM Simulator
                                3- Shopping Bill Calculator     
                                4- Restaurant Ordering System      
                                5- Electricity Bill Calculator      
                                6- Parking Fee Calculator      
                                7- Employee Salary Calculator    
                                8- Simple Bank Calculator      
                                9- Cinema Ticket Booking           
                                10- Library Book Tracker
                                
                                choice a number  : """))
                
                if not 0 <= choice <= 10 :
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid value please choice a value from [0 - 10]  : ")

        if choice == 0 :
            break 

        match choice:
            case 1 :
                grade_calculator()
                pause()
                break
            case 2 :
                ATM_simulator()
                pause()
                break
            case 3 :
                Shopping_Bill_Calculator()
                pause()
                break
            case 4 :
                restaurant_ordering()
                pause()
                break
            case 5 :
                electricity_bill()
                pause()
                break
            case 6 :
                parking_fee()
                pause()
                break
            case 7 :
                calculate_employee_salary()
                pause()
                break
            case 8 :
                Simple_Bank_Account()
                pause()
                break 
            case 9 :
                cinema_booking()
                pause()
                break
            case 10 :
                library_book_tracker()
                pause()
                break

        
while True:
    while True:
        try :
            show_title("PYTHON MINI-PROJECT - MAIN MENU")
            print("  1. Mathematical Applications")
            print("  2. Games and Entertainment")
            print("  3. Everyday Applications")
            print("  0. Quit")
            choice = int(input("Choose a category (0 - 3) : "))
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




