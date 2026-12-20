# ==========================================================
# Tâche 2 : Even or Odd Detector
# ==========================================================

def even_odd_detector():
    """Ask for a whole number and say if it is even or odd."""
    print("\n--- Even or Odd Detector ---")

    # On redemande tant que l'utilisateur ne tape pas un entier
    while True:
        text = input("Enter a whole number: ").strip()
        try:
            number = int(text)
            break
        except ValueError:
            print("This is not a whole number, try again.")

    # Un nombre est pair si le reste de la division par 2 est 0
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


# ==========================================================
# Tâche 7 : Temperature Converter
# ==========================================================

def temperature_converter():
    """Convert a temperature from Celsius to Fahrenheit or the opposite."""
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Your choice (1 or 2): ").strip()

    if choice != "1" and choice != "2":
        print("Invalid choice.")
        return

    # Lire la température (on accepte la virgule : 36,6 -> 36.6)
    while True:
        text = input("Enter the temperature: ").strip().replace(",", ".")
        try:
            temp = float(text)
            break
        except ValueError:
            print("Please enter a number.")

    if choice == "1":
        if temp < -273.15:
            print("Impossible, this is below absolute zero.")
        else:
            fahrenheit = temp * 9 / 5 + 32
            print(f"{temp} °C = {fahrenheit:.2f} °F")
    else:
        if temp < -459.67:
            print("Impossible, this is below absolute zero.")
        else:
            celsius = (temp - 32) * 5 / 9
            print(f"{temp} °F = {celsius:.2f} °C")


