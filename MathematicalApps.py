import math

def multiplication_table():
    from Project.Menu import show_title
    """Project 5: Display the multiplication table of a number."""

    show_title("MULTIPLICATION TABLE")

    # Ask the user for a number between 1 and 1000
    while True:
        try:
            number = int(input("Enter a number (1-1000): "))

            if not 1 <= number <= 1000:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid input! Please enter an integer between 1 and 1000.")

    # Ask how many multiplication operations to display
    while True:
        try:
            limit = int(input("Up to which multiplier? (1-20): "))

            if not 1 <= limit <= 20:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid input! Please enter a multiplier between 1 and 20.")

    # Display the multiplication table
    print("=================== RESULT ========================")

    for i in range(1, limit + 1):
        print(f"{number} x {i} = {number * i}")


def days_converter():
    from Project.Menu import show_title
    """Project 6: Convert a number of days into years, months, and days."""

    show_title("NUMBER OF DAYS CONVERTER")

    print("(Approximation: 1 year = 365 days, 1 month = 30 days)")

    # Ask the user to enter the number of days
    while True:
        try:
            days = int(input("Enter a number of days (0-1,000,000): "))

            if not 0 <= days <= 1000000:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid input! Please enter a number between 0 and 1,000,000.")

    # Convert days into years, months, and remaining days
    years = days // 365            # // : Integer division
    remaining = days % 365         # %  : Remainder of division
    months = remaining // 30
    remaining_days = remaining % 30

    # Display the conversion result
    print("==================== RESULT ========================")

    print(f"{days} days = {years} year(s), {months} month(s), and {remaining_days} day(s)")


def check_prime():
    from Project.Menu import show_title
    """Project 3: Check whether a number is prime."""

    show_title("CHECK IF A NUMBER IS PRIME")

    # Ask the user to enter an integer
    while True:
        try:
            number = int(input("Enter the number you want to check: "))
            break

        except (ValueError, TypeError):
            print("Invalid input! Please enter an integer.")

    # A prime number must be greater than 1
    prime = number >= 2   # it must return True or False 

    # Check whether the number is divisible by another number
    for i in range(2, number):
        if number % i == 0:
            prime = False
            break

    # Display the result
    if prime:
        print(f"{number} is a prime number.")

    else:
        print(f"{number} is not a prime number.")


def BMI_calcolator():
    from Project.Menu import show_title
    """Project 8: Calculate the Body Mass Index (BMI)."""

    show_title("BMI CALCULATOR")

    # Ask for the person's height in centimeters
    while True:
        try:
            taille = float(input("Enter the person's height in cm: "))

            if not 0 < taille <= 250:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid height! Please enter a value between 0 and 250 cm.")

    # Ask for the person's weight in kilograms
    while True:
        try:
            poid = float(input("Enter the person's weight in kg: "))

            if not 0 < poid <= 250:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid weight! Please enter a value between 0 and 250 kg.")

    # Convert height from centimeters to meters
    taille = taille / 100

    # Calculate BMI using the formula: weight / height squared
    BMI = poid / (taille ** 2)

    # Display the calculated BMI
    print("\n==================== RESULT ====================")

    print(f"Height: {taille * 100:.2f} cm")
    print(f"Weight: {poid:.2f} kg")
    print(f"BMI: {BMI:.2f} kg/m²")


def Quadratic_Equation_Solver():
    from Project.Menu import show_title
    """Project 10: Solve a quadratic equation."""

    show_title("QUADRATIC EQUATION SOLVER")

    print("To solve a quadratic equation, enter the values of a, b, and c.")
    print("The coefficient 'a' must not be equal to zero.")
    print("Equation format: ax² + bx + c = 0")

    # Ask for the coefficient a (must not be zero)
    while True:
        try:
            a = float(input("Enter the value of 'a': "))

            if a == 0:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid value! 'a' must be a non-zero number.")

    # Ask for the coefficient b
    while True:
        try:
            b = float(input("Enter the value of 'b': "))
            break

        except (ValueError, TypeError):
            print("Invalid input! Please enter a valid number for 'b'.")

    # Ask for the coefficient c
    while True:
        try:
            c = float(input("Enter the value of 'c': "))
            break

        except (ValueError, TypeError):
            print("Invalid input! Please enter a valid number for 'c'.")

    # Calculate the discriminant: delta = b² - 4ac
    delta = (b ** 2) - 4 * (a) * (c)

    print("\n==================== RESULT ====================")
    print(f"Discriminant (Delta) = {delta}")

    # Case 1: Negative discriminant -> No real solutions
    if delta < 0:
        print("The equation has no real solutions.")

    # Case 2: Zero discriminant -> One real solution
    elif delta == 0:
        solution = -b / (2 * a)

        print("The equation has one real solution:")
        print(f"x = {solution}")

    # Case 3: Positive discriminant -> Two real solutions
    else:
        solution1 = (-b + math.sqrt(delta)) / (2 * a)
        solution2 = (-b - math.sqrt(delta)) / (2 * a)

        print("The equation has two real solutions:")
        print(f"x1 = {solution1}")
        print(f"x2 = {solution2}")
