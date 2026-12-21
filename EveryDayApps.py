
def restaurant_ordering():
    from Project.Menu import show_title

    """Project 24: Display a menu, take orders and calculate the final price."""

    show_title("RESTAURANT ORDERING SYSTEM")

    dishes = ("Pizza", "Burger", "Chawarma", "Couscous", "Salad", "Juice", "Coffee")
    prices = (600, 450, 350, 700, 250, 150, 100)

    receipt = ""      # Stores the receipt line by line as a string.
    total = 0         # Stores the total price of all selected dishes.
    selected = []     # Stores the selected dishes, quantities and prices.

    while True:
        print("\n--- MENU ---")

        # Display all available dishes and their corresponding prices.
        for i in range(len(dishes)):
            print(f"  {i + 1}. {dishes[i]} - {prices[i]} DA")

        print("  0. Finish the order")

        # Ask the customer to select a dish.
        while True:
            choice = input("Enter a dish name (or 'done' to finish): ").strip().lower()

            if choice == 'done':
                break

            # Check whether the selected dish exists in the menu.
            elif choice not in [dish.lower() for dish in dishes]:
                print("Dish not found. Please select a dish from the menu.")

            # Prevent the customer from selecting the same dish twice.
            elif choice in [select[0] for select in selected]:
                print("This dish has already been added to your order.")

            else:
                break

        # Finish the ordering process if the customer enters 'done'.
        if choice == 'done':
            break

        # Ask for the quantity and validate the entered value.
        while True:
            try:
                quantity = int(input("Enter the quantity (1-20): "))

                if not 1 <= quantity <= 20:
                    raise ValueError

                break

            except (ValueError, TypeError):
                print("Invalid quantity. Please enter a value between 1 and 20.")

        # Find the index of the selected dish in the menu.
        for i in range(len(dishes)):
            if dishes[i].lower() == choice:
                dish = i
                break

        # Calculate the price of the selected dish.
        line_price = prices[dish] * quantity
        total += line_price

        # Add the selected dish information to the receipt.
        receipt += f"  {quantity} x {dishes[dish]} ({prices[dish]} DA) = {line_price} DA\n"

        print(f"Added successfully: {quantity} x {dishes[dish]}")

        # Store the dish, its quantity and its total price.
        selected.append((dishes[dish], quantity, line_price))

        # Ask whether the customer wants to select another dish.
        while True:
            try:
                other_dish = input("Would you like to order another dish? (yes/no): ").strip().lower()

                if other_dish not in ['yes', 'no']:
                    raise ValueError

                break

            except (ValueError, TypeError):
                print("Invalid choice. Please enter 'yes' or 'no'.")

        if other_dish == 'no':
            break

    # Display the final bill if at least one dish was selected.
    if selected:
        discount = 0

        # Apply a 10% discount when the total reaches 3000 DA.
        if total >= 3000:
            discount = total * 10 // 100

        show_title("BILL")

        print(receipt, end="")
        print("-" * 40)

        print(f"  Subtotal: {total} DA")

        if discount > 0:
            print(f"  Discount (10%): -{discount} DA")

        print(f"  TOTAL: {total - discount} DA")

        # Display a summary of all selected dishes.
        print("\n--- ORDER SUMMARY ---")

        for tup in selected:
            print(f"{tup[0]} - Quantity: {tup[1]} - Total: {tup[2]} DA")

        print(f"\nOriginal total: {total} DA")
        print(f"Discount: {discount} DA")
        print(f"Final amount to pay: {total - discount} DA")

    else:
        print("\nNo order was placed. See you next time!")


def parking_fee():
    from Project.Menu import show_title

    """Project 26: Calculate the parking fee based on the parking duration."""

    show_title("PARKING FEE CALCULATOR")

    # Display the parking rates and payment rules.
    print("Rates: First 15 minutes are free.")
    print("       First 2 hours: 100 DA per hour.")
    print("       After 2 hours: 50 DA per hour.")
    print("       Maximum fee: 800 DA per day.")
    print("Every started hour is charged.\n")

    # Ask the user for the parking duration.
    while True:
        try:
            hours = int(input("Enter the number of hours parked (0-23): "))
            minutes = int(input("Enter the extra minutes (0-59): "))

            # Validate the entered hours and minutes.
            if not 0 <= hours <= 23 or not 0 <= minutes <= 59:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid time. Please enter hours (0-23) and minutes (0-59).")

    # Convert the complete parking duration into minutes.
    total_minutes = hours * 60 + minutes

    # The first 15 minutes are free.
    if total_minutes <= 15:
        billed_hours = 0
        fee = 0

    else:
        # Calculate the number of started hours.
        billed_hours = hours

        if minutes > 0:
            billed_hours += 1

        # Calculate the fee according to the parking duration.
        if billed_hours <= 2:
            fee = billed_hours * 100

        else:
            fee = 2 * 100 + (billed_hours - 2) * 50

        # Apply the maximum daily parking fee.
        if fee > 800:
            fee = 800

    # Display the final parking information.
    print()
    print(f"Parking duration: {hours} h {minutes} min")
    print(f"Billable hours: {billed_hours}")
    print(f"Parking fee: {fee} DA")


def Shopping_Bill_Calculator():
    from Project.Menu import show_title

    """Project 23: Display products, enter quantities and calculate the total bill."""

    show_title("SHOPPING BILL CALCULATOR")

    start = input("Press Enter to start: ")

    # Store the available products and their prices.
    products = {
        "Laptop": 120000,
        "Mouse": 2500,
        "Keyboard": 4000,
        "Headphones": 6000,
        "USB Flash Drive": 1800,
        "Monitor": 35000,
        "Webcam": 7500,
        "Printer": 28000,
        "Speakers": 5000
    }

    token = []  # Stores the selected products and their information.
    total = 0   # Stores the total bill.

    # Display all available products and their prices.
    for product, price in products.items():
        print(f"{product} - {price} DA")

    while True:
        try:
            # Ask the customer to enter a product name.
            choice = input("Enter a product name (or 'exit' to finish): ").strip().lower()

            if choice.isdigit():
                raise ValueError

            if choice == 'exit':
                break

            # Ask the customer to confirm or cancel the selection.
            while True:
                try:
                    confirm = input(
                        "Enter 'confirm' to proceed or 'cancel' to cancel: "
                    ).strip().lower()

                    if confirm not in ['confirm', 'cancel']:
                        raise ValueError

                    break

                except (ValueError, TypeError):
                    print("Invalid choice. Please enter 'confirm' or 'cancel'.")

            if confirm == 'confirm':

                # Check whether the entered product exists.
                if choice not in [product.strip().lower() for product in products.keys()]:
                    print("Product not found. Please try again.")

                else:
                    # Retrieve the original product name from the dictionary.
                    for product in products.keys():
                        if product.strip().lower() == choice:
                            choice = product
                            break

                    # Ask for the product quantity.
                    while True:
                        try:
                            quantity = int(input(
                                f"Enter the quantity of {choice} you want to buy: "
                            ))

                            if quantity <= 0:
                                raise ValueError

                            break

                        except (ValueError, TypeError):
                            print("Invalid quantity. Please enter a positive number.")

                    # Add the selected product and its quantity to the shopping list.
                    token.append((choice, products[choice], quantity))

                    # Update the total bill.
                    total += products[choice] * quantity

        except (ValueError, TypeError):
            print("Invalid product name. Please try again.")

    # Display the final shopping receipt.
    print("\n--- YOUR SHOPPING RECEIPT ---")

    for product in token:
        print(
            f"{product[0]} - {product[1]} DA - "
            f"{product[2]} pieces - {product[1] * product[2]} DA"
        )

    print("-" * 40)
    print(f"Total amount to pay: {total} DA")


def Simple_Bank_Account():
    from Project.Menu import show_title

    """Project 28: Simulate basic bank account operations."""

    show_title("SIMPLE BANK ACCOUNT")

    start = input("Press Enter to start: ")

    # Initialize the bank account with a zero balance.
    account = {
        'Balance': 0
    }

    while True:
        try:
            # Display the available banking operations.
            print("""
                    0 - Exit
                    1 - Check Balance
                    2 - Deposit Money
                    3 - Withdraw Money
            """)

            # Ask the user to select an operation.
            choice = int(input("Enter the number of the operation you want to perform: "))

            # Validate the selected operation.
            if not 0 <= choice <= 3:
                raise ValueError

            if choice == 0:
                print("Thank you for using our banking system!")
                break

            # Display the current account balance.
            elif choice == 1:
                print(f"Your current balance is: {account['Balance']} DA\n")

            # Deposit money into the account.
            elif choice == 2:
                while True:
                    try:
                        deposit = float(input("Enter the amount you want to deposit: "))

                        # A deposit must be strictly positive.
                        if deposit <= 0:
                            raise ValueError

                        break

                    except (ValueError, TypeError):
                        print("Invalid deposit amount. Please enter a positive value.")

                # Update the account balance.
                account['Balance'] += deposit

                print("Money deposited successfully!")
                print(f"Your new balance is: {account['Balance']} DA")

            # Withdraw money from the account.
            else:
                while True:
                    try:
                        withdraw = float(input("Enter the amount you want to withdraw: "))

                        # A withdrawal must be strictly positive.
                        if withdraw <= 0:
                            raise ValueError

                        # Check whether the account has enough money.
                        elif withdraw > account['Balance']:
                            print("Insufficient funds. Please enter a smaller amount.")

                        else:
                            break

                    except (ValueError, TypeError):
                        print("Invalid withdrawal amount. Please try again.")

                # Update the account balance after the withdrawal.
                account['Balance'] -= withdraw

                print("Money withdrawn successfully!")
                print(f"Your new balance is: {account['Balance']} DA")

        except (ValueError, TypeError):
            print("Invalid choice. Please enter a number between 0 and 3.")


# ==========================================================
# Tâche 21 : Student Grade Calculator
# ==========================================================

def grade_calculator():
    from Project.Menu import show_title
    """Enter marks out of 20, compute the average and say if the student passes."""
    show_title(" Student Grade Calculator ")

    # Nombre de matières : seulement des chiffres et plus que 0
    count = input("How many subjects? ").strip()
    while not count.isdigit() or int(count) == 0:
        count = input("Please enter a positive whole number: ").strip()
    count = int(count)

    total = 0
    for i in range(1, count + 1):
        # On redemande la note tant qu'elle n'est pas un nombre entre 0 et 20
        while True:
            text = input(f"Mark of subject {i}: ").strip().replace(",", ".")
            try:
                mark = float(text)
            except ValueError:
                print("Please enter a number.")
                continue
            if 0 <= mark <= 20:
                break
            print("The mark must be between 0 and 20.")
        total += mark

    average = total / count
    print(f"\nAverage: {average:.2f} / 20")

    if average >= 16:
        print("Mention: Very good")
    elif average >= 14:
        print("Mention: Good")
    elif average >= 12:
        print("Mention: Fairly good")
    elif average >= 10:
        print("Mention: Pass")

    if average >= 10:
        print("The student passes.")
    else:
        print("The student fails.")


# ==========================================================
# Tâche 25 : Electricity Bill Calculator
# ==========================================================

def electricity_bill():
    from Project.Menu import show_title

    """Calculate an electricity bill from the energy consumed in kWh."""
    show_title(" Electricity Bill Calculator ")
    
    # Prix par tranche en DA/kWh (valeurs d'exemple)
    price_1 = 1.78    # de 0 à 100 kWh
    price_2 = 4.18    # de 101 à 200 kWh
    price_3 = 5.48    # plus de 200 kWh

    while True:
        text = input("Energy consumed (kWh): ").strip().replace(",", ".")
        try:
            kwh = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if kwh >= 0:
            break
        print("The consumption cannot be negative.")

    # Calcul par tranches : plus on consomme, plus le kWh est cher
    if kwh <= 100:
        cost = kwh * price_1
    elif kwh <= 200:
        cost = 100 * price_1 + (kwh - 100) * price_2
    else:
        cost = 100 * price_1 + 100 * price_2 + (kwh - 200) * price_3

    tax = cost * 0.19     # taxe de 19 %
    total = cost + tax

    print(f"Energy cost: {cost:.2f} DA")
    print(f"Tax (19%):   {tax:.2f} DA")
    print(f"Total:       {total:.2f} DA")


# ==========================================================
# Tâche 29 : Cinema Ticket Booking
# ==========================================================

def cinema_booking():
    """Choose a movie, book seats and pay the total price."""
    print("\n--- Cinema Ticket Booking ---")

    seats_left = 20   # places disponibles dans la salle
    total = 0         # montant total à payer

    while True:
        # Afficher les films
        print("\nMovies:")
        print("1. Action movie   - 500 DA")
        print("2. Comedy movie   - 400 DA")
        print("3. Cartoon movie  - 300 DA")
        print("0. Finish and pay")
        print("Seats left:", seats_left)

        choice = input("Your choice: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            movie = "Action movie"
            price = 500
        elif choice == "2":
            movie = "Comedy movie"
            price = 400
        elif choice == "3":
            movie = "Cartoon movie"
            price = 300
        else:
            print("Invalid choice, try again.")
            continue

        # Nombre de places : un nombre entier positif
        seats = input("How many seats? ").strip()
        while not seats.isdigit() or int(seats) == 0:
            seats = input("Please enter a positive whole number: ").strip()
        seats = int(seats)

        # Vérifier qu'il reste assez de places
        if seats > seats_left:
            print("Sorry, only", seats_left, "seats left.")
            continue

        # Réduction de 10% pour 5 places ou plus
        cost = seats * price
        if seats >= 5:
            cost = cost * 0.9
            print("Group discount: -10%")

        seats_left -= seats
        total += cost
        print(f"Booked {seats} seat(s) for {movie}: {cost:.0f} DA")

        if seats_left == 0:
            print("The cinema is full!")
            break

    print(f"\nTotal to pay: {total:.0f} DA")
    print("Thank you, enjoy the movie!")


def ATM_simulator():
    from Project.Menu import show_title

    """Project 22: Simulate an ATM with basic banking operations."""

    show_title("ATM SIMULATOR")

    # Initialize the bank account with a zero balance.
    account = {
        'Balance': 0
    }

    while True:
        try:
            # Display the available ATM operations.
            print("""
                    0 - Exit
                    1 - Check Balance
                    2 - Deposit Money
                    3 - Withdraw Money
            """)

            # Ask the user to select an operation.
            choice = int(input("Choose the operation you want to perform: "))

            # Validate the selected operation.
            if not 0 <= choice <= 3:
                raise ValueError

            if choice == 0:
                print("Thank you for using our ATM simulator!")
                break

            # Display the current account balance.
            elif choice == 1:
                print(f"Your current balance is: {account['Balance']} DA\n")

            # Deposit money into the account.
            elif choice == 2:
                while True:
                    try:
                        deposit = float(input("Enter the amount you want to deposit: "))

                        # A deposit must be strictly positive.
                        if deposit <= 0:
                            raise ValueError

                        break

                    except (ValueError, TypeError):
                        print("Invalid deposit amount. Please enter a positive value.")

                # Update the account balance.
                account['Balance'] += deposit

                print("Money deposited successfully!")
                print(f"Your new balance is: {account['Balance']} DA")

            # Withdraw money from the account.
            else:
                while True:
                    try:
                        withdraw = float(input("Enter the amount you want to withdraw: "))

                        # A withdrawal must be strictly positive.
                        if withdraw <= 0:
                            raise ValueError

                        # Check whether the account has enough money.
                        elif withdraw > account['Balance']:
                            print("Insufficient funds. Please enter a smaller amount.")

                        else:
                            break

                    except (ValueError, TypeError):
                        print("Invalid withdrawal amount. Please try again.")

                # Update the account balance after the withdrawal.
                account['Balance'] -= withdraw

                print("Money withdrawn successfully!")
                print(f"Your new balance is: {account['Balance']} DA")

        except (ValueError, TypeError):
            print("Invalid choice. Please enter a number between 0 and 3.")
            

def calculate_employee_salary():
    from Project.Menu import show_title

    """Project 27: Calculate the salary of an employee based on hours worked and hourly rate."""

    show_title("EMPLOYEE SALARY CALCULATOR")

    while True:
        try:
            # Ask for the number of hours worked.
            hours_worked = float(input("Enter the number of hours worked: "))

            if hours_worked < 0:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid input. Please enter a non-negative number.")

    while True:
        try:
            # Ask for the hourly rate.
            hourly_rate = float(input("Enter the hourly rate (DA): "))

            if hourly_rate < 0:
                raise ValueError

            break

        except (ValueError, TypeError):
            print("Invalid input. Please enter a non-negative number.")

    # Calculate the gross salary.
    gross_salary = hours_worked * hourly_rate

    # Calculate deductions (for example, 10% tax).
    deductions = gross_salary * 0.10
    net_salary = gross_salary - deductions

    # Display the salary details.
    print(f"\nGross Salary: {gross_salary:.2f} DA")
    print(f"Deductions (10%): {deductions:.2f} DA")
    print(f"Net Salary: {net_salary:.2f} DA")


def library_book_tracker():
    from Project.Menu import show_title

    """Project 30: Track borrowed books and their return dates."""

    show_title("LIBRARY BOOK TRACKER")

    borrowed_books = []  # List to store borrowed books and their return dates.

    while True:
        print("""
                0 - Exit
                1 - Borrow a Book
                2 - Return a Book
                3 - View Borrowed Books
        """)

        try:
            choice = int(input("Choose an operation: "))

            if choice == 0:
                print("Thank you for using the Library Book Tracker!")
                break

            elif choice == 1:
                book_title = input("Enter the title of the book to borrow: ").strip()
                return_date = input("Enter the return date (YYYY-MM-DD): ").strip()
                borrowed_books.append((book_title, return_date))
                print(f"Book '{book_title}' borrowed successfully. Return by {return_date}.")

            elif choice == 2:
                book_title = input("Enter the title of the book to return: ").strip()
                for book in borrowed_books:
                    if book[0].lower() == book_title.lower():
                        borrowed_books.remove(book)
                        print(f"Book '{book_title}' returned successfully.")
                        break
                else:
                    print(f"No record found for '{book_title}'.")

            elif choice == 3:
                if not borrowed_books:
                    print("No books currently borrowed.")
                else:
                    print("\n--- Borrowed Books ---")
                    for book in borrowed_books:
                        print(f"Title: {book[0]}, Return Date: {book[1]}")

            else:
                print("Invalid choice. Please select a valid operation.")

        except ValueError:
            print("Invalid input. Please enter a number corresponding to an operation (0-3).")