import random
import secrets
import string


def number_guessing_game():
    from Project.Menu import show_title
    """Project 11: The player tries to guess a randomly generated number."""

    show_title("NUMBER GUESSING GAME")

    # Generate a random number between 1 and 100
    secret = random.randint(1, 100)
    max_attempts = 7
    attempts = 0
    found = False

    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts.")

    # Continue until the player finds the number or runs out of attempts
    while attempts < max_attempts and not found:

        # Validate the player's input
        while True:
            try:
                guess = int(input(f"Attempt {attempts + 1}: What's your guess? "))

                if not 1 <= guess <= 100:
                    raise ValueError

                break

            except (ValueError, TypeError):
                print("Invalid input! Please enter an integer between 1 and 100.")

        attempts += 1

        # Give the player a hint
        if guess < secret:
            print("Too low!")

        elif guess > secret:
            print("Too high!")

        else:
            found = True

    # Display the final result
    if found:
        print(f"\nBravo! You found {secret} in {attempts} attempt(s).")

    else:
        print(f"\nGame over! The number was {secret}.")


def quiz_game():
    from Project.Menu import show_title
    """Project 13: Ask questions, check the answers, and display the final score."""

    show_title("QUIZ GAME")

    # Two parallel tuples: each question corresponds to an answer at the same index
    questions = (
        "What is the capital of Algeria?\n  a) Oran   b) Algiers   c) Constantine",
        "What does len(\"Python\") return?\n  a) 5   b) 6   c) 7",
        "Which keyword creates a function in Python?\n  a) func   b) define   c) def",
        "What is the result of 7 % 2?\n  a) 1   b) 3   c) 3.5",
        "How many minutes are there in 2 hours?\n  a) 120   b) 100   c) 200",
    )

    answers = ("b", "b", "c", "a", "a")

    score = 0
    total = len(questions)

    # Display each question and check the player's answer
    for i in range(total):

        print(f"\nQuestion {i + 1}/{total}: {questions[i]}")

        answer = input("Your answer (a, b, or c): ").strip().lower()

        # Ask again until the player enters a valid choice
        while answer not in ("a", "b", "c"):
            answer = input("Invalid choice! Please type a, b, or c: ").strip().lower()

        # Check whether the answer is correct
        if answer == answers[i]:
            print("Correct!")
            score += 1

        else:
            print(f"Wrong! The correct answer was {answers[i]}.")

    # Calculate and display the final score
    percent = score * 100 / total

    print(f"\nFinal score: {score}/{total} ({percent:.0f}%)")

    if percent == 100:
        print("Perfect! Excellent work!")

    elif percent >= 60:
        print("Good job! Keep it up!")

    else:
        print("Keep practising! You can do better!")


def Random_Password_Generator():
    from Project.Menu import show_title
    """Project 14: Generate a secure random password."""

    show_title("RANDOM PASSWORD GENERATOR")

    # Combine letters, digits, and punctuation characters
    chars = string.ascii_letters + string.digits + string.punctuation

    # Generate a secure password containing 16 characters
    password = ''.join(secrets.choice(chars) for length in range(16))

    print("Your password has been generated:")
    print(f"{password}")
    print("Keep your password safe and never share it with anyone!")


def Coin_Toss_Simulator():
    from Project.Menu import show_title
    """Project 16: Simulate a coin toss."""

    show_title("COIN TOSS SIMULATOR")

    start = input("Press Enter to start the game: ")

    # Possible results of a coin toss
    possibilities = ['heads', 'tails']

    attempts = 1

    # Generate and display the first result
    result = random.choice(possibilities)
    print(f"The result of toss number {attempts} is: {result}")

    # Allow the player to toss the coin again
    while True:
        try:
            choice = input("Would you like to try again? (yes/no): ").strip().lower()

            # Validate the player's choice
            if choice not in ['yes', 'no']:
                raise ValueError

            if choice == 'yes':
                attempts += 1
                result = random.choice(possibilities)

                print(f"The result of toss number {attempts} is: {result}")

            else:
                print("Thanks for playing! See you next time!")
                break

        except (ValueError, TypeError):
            print("Invalid choice! Please enter 'yes' or 'no'.")


def Mathematical_Challenge_Game():
    from Project.Menu import show_title
    """Project 20: Test your mathematical skills with random calculations."""

    show_title("MATHEMATICAL CHALLENGE GAME")

    start = input("Press Enter to start the game: ")

    score = 0

    # Generate 15 random mathematical questions
    for i in range(15):

        # Generate two random numbers between 1 and 20
        a = random.randint(1, 20)
        b = random.randint(1, 20)

        # Randomly select a mathematical operation
        operation = random.choice(['+', '-', '*'])

        if operation == '+':

            # Ask the player for the result and validate the input
            while True:
                try:
                    answer = float(input(f"What is {a} + {b}? "))
                    break

                except (ValueError, TypeError):
                    print("Invalid input! Please enter a number.")

            # Check the answer
            if a + b == answer:
                print("Correct!")
                score += 1

            else:
                print(f"Wrong! The correct answer was {a + b}.")

        elif operation == '-':

            # Ask the player for the result and validate the input
            while True:
                try:
                    answer = float(input(f"What is {a} - {b}? "))
                    break

                except (ValueError, TypeError):
                    print("Invalid input! Please enter a number.")

            # Check the answer
            if a - b == answer:
                print("Correct!")
                score += 1

            else:
                print(f"Wrong! The correct answer was {a - b}.")

        elif operation == '*':

            # Ask the player for the result and validate the input
            while True:
                try:
                    answer = float(input(f"What is {a} * {b}? "))
                    break

                except (ValueError, TypeError):
                    print("Invalid input! Please enter a number.")

            # Check the answer
            if a * b == answer:
                print("Correct!")
                score += 1

            else:
                print(f"Wrong! The correct answer was {a * b}.")

    # Display the final score after all 15 questions
    print(f"\nGame finished! Your final score is: {score}/15")

    percent = score * 100 / 15
    print(f"Your success rate is: {percent:.0f}%")

    if percent == 100:
        print("Outstanding! You are a math genius!")

    elif percent >= 60:
        print("Well done! You have good mathematical skills.")

    else:
        print("Keep practising! You will improve with time.")