
def restaurant_ordering():
    from Project.Menu import show_title
    """Project 24: display a menu, take orders and calculate the final price."""

    show_title("RESTAURANT ORDERING SYSTEM")
    dishes = ("Pizza", "Burger", "Chawarma", "Couscous", "Salad", "Juice", "Coffee")
    prices = (600, 450, 350, 700, 250, 150, 100)

    receipt = ""      # le ticket, construit ligne par ligne (une chaine de caracteres)
    total = 0
    selected = []

    while True :
        print("\n--- MENU ---")
        for i in range(len(dishes)):
            print(f"  {i + 1}. {dishes[i]}{prices[i]} DA")
        print("  0. Finish the order")

        while True:
            choice = input("Your choice: ( enter 'done' if there is no orders ) ").strip().lower()
            if choice == 'done':
                break 
            elif choice not in [dish.lower() for dish in dishes] :
                print(f"please select a dish from {dishes} : ")
            elif choice in [select[0] for select in selected]:
                print("order already token ")
            else:
                break 

        if choice == 'done':
            break 
            
        while True:
            try :
                quantity = int(input("Quantity (1-20): "))
                if not 1 <= quantity <= 20:
                    raise ValueError
                break 
            except (ValueError, TypeError):
                print("Invalid quantity value please choice between ( 1 - 20 ) :")

        for i in range(0, len(dishes)):
            if dishes[i].lower() == choice:
                dish = i
                break 

        if dish:
            line_price = prices[dish] * quantity
            total += line_price
            receipt += f"  {quantity} x {prices[dish]} = {line_price} DA\n"
            print(f"  Added: {quantity} x {prices[dish]}")
            
            selected.append((choice, quantity, line_price))

        while True :
            try:
                other_dish = input(" You wanna take another dish ?? (Select 'yes' or 'no'): ").strip().lower()
                if other_dish not in ['yes' , 'no']:
                    raise ValueError
                break 
            except (ValueError):
                print("Invalid value please select 'yes' or 'no' :")

        if other_dish == 'no':
            break 

    if selected :
        if total == 0:
            print("\nNo order. See you next time!")
        else:
            discount = 0
            if total >= 3000:
                discount = total * 10 // 100       # 10 % de remise
            show_title("BILL")
            print(receipt, end="")
            print("-" * 40)
            print(f"  {'Subtotal '} {total} DA")
            if discount > 0:
                print(f"  {'Discount (10%) '}{-discount } DA")
            print(f"  {'TOTAL '}{total - discount } DA")


        for tup in selected:
            print(f"{tup[0] } - {tup[1] } - {tup[2] }  ")

        print(f"Total = {total } with discount = {discount if discount else 0 }  ")
        print(f"You should pay {total - discount } DA ")


def parking_fee():
    from Project.Menu import show_title
    """Project 26: calculate the parking fee from the time parked."""
    show_title("PARKING FEE CALCULATOR")

    print("Rates: first 15 minutes free")
    print("       first 2 hours: 100 DA per hour")
    print("       after 2 hours: 50 DA per hour")
    print("       maximum: 800 DA per day")
    print("Every started hour is paid.\n")

    hours = input("Hours parked (0-23): ")
    minutes = input("Extra minutes (0-59): ")
    total_minutes = hours * 60 + minutes

    if total_minutes <= 15:
        billed_hours = 0
        fee = 0
    else:
        billed_hours = hours
        if minutes > 0:
            billed_hours += 1                  # une heure commencee est payee
        if billed_hours <= 2:
            fee = billed_hours * 100
        else:
            fee = 2 * 100 + (billed_hours - 2) * 50
        if fee > 800:
            fee = 800                          # plafond par jour

    print()
    print(f"Time parked : {hours} h {minutes} min")
    print(f"Hours billed: {billed_hours}")
    print(f"Fee to pay  : {fee} DA")
