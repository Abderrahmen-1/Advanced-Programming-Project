
def multiplication_table():
    from Project.Menu import show_title
    """Project 5: display the multiplication table of a number."""

    show_title("MULTIPLICATION TABLE")
    while True:
        try :
            number = int(input("Enter a number (1-1000): "))
            if not 1 <= number <= 1000:
                raise ValueError
            break 
        except (ValueError, TypeError) :
            print("invalid number value try again :  ")

    while True:
            try :
                limit = int(input("Up to which multiplier? (1-20): "))
                if not 1 <= limit <= 20:
                    raise ValueError
                break 
            except (ValueError, TypeError) :
                print("invalid limit value try again :  ")

    print("=================== RESULT ========================")
    for i in range(1, limit + 1):
        print(f"{number} x {i} = {number * i}") 


def days_converter():
    from Project.Menu import show_title
    """Project 6: convert a number of days into years, months and days."""
    show_title("NUMBER OF DAYS CONVERTER")
    print("(approximation: 1 year = 365 days, 1 month = 30 days)")
    while True:
        try :
            days = int(input("Enter a number of days (0- 1.000.000): "))
            if not 0 <= days <= 1000000 :
                raise ValueError
            break 
        except (ValueError, TypeError):
            print("Invalid Days number Try a value on the interval (0 - 1.000.000) : ")

    years = days // 365            # // : division entiere
    remaining = days % 365         # %  : reste de la division
    months = remaining // 30
    remaining_days = remaining % 30

    print("==================== RESULT ==================================")
    print(f"{days} days = {years} year(s), {months} month(s) and {remaining_days} day(s)")

