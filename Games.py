
import random 

def number_guessing_game():
    from Project.Menu import show_title
    """Project 11: the player tries to guess a random number."""
    show_title("NUMBER GUESSING GAME")

    secret = random.randint(1, 100)
    max_attempts = 7
    attempts = 0
    found = False

    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts.")
    while attempts < max_attempts and not found:
        while True :
            try:
                guess = int(input(f"Attempt {attempts + 1}: your guess? "))
                if not 1 <= guess <= 100:
                    raise ValueError
                break
            except (ValueError, TypeError):
                print("Invalid geussing value try again with a value where :  0 <= value <= 100 : ")

        attempts += 1
        if guess < secret:
            print("  Too low!")
        elif guess > secret:
            print("  Too high!")
        else:
            found = True

    if found:
        print(f"\nBravo! You found {secret} in {attempts} attempt(s).")
    else:
        print(f"\nGame over! The number was {secret}.")


def quiz_game():
    from Project.Menu import show_title
    """Project 13: ask questions, check the answers and give a final score."""
    show_title("QUIZ GAME")
    # Deux tuples "paralleles" : la question i correspond a la reponse i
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
    for i in range(total):
        print(f"\nQuestion {i + 1}/{total}: {questions[i]}")
        answer = input("Your answer (a, b or c): ").strip().lower()
        while answer not in ("a", "b", "c"):
            answer = input("Please type a, b or c: ").strip().lower()
        if answer == answers[i]:
            print("  Correct!")
            score += 1
        else:
            print(f"  Wrong! The correct answer was {answers[i]}.")

    percent = score * 100 / total
    print(f"\nFinal score: {score}/{total} ({percent:.0f}%)")
    if percent == 100:
        print("Perfect!")
    elif percent >= 60:
        print("Good job!")
    else:
        print("Keep practising!")
