# ==========================================================
# Tâche 21 : Student Grade Calculator
# ==========================================================

def grade_calculator():
    """Enter marks out of 20, compute the average and say if the student passes."""
    print("\n--- Student Grade Calculator ---")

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
    """Calculate an electricity bill from the energy consumed in kWh."""
    print("\n--- Electricity Bill Calculator ---")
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

