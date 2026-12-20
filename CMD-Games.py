import random


# ==========================================================
# Tâche 12 : Rock Paper Scissors
# ==========================================================

def rock_paper_scissors():
    """Play 3 rounds of rock, paper, scissors against the computer."""
    print("\n--- Rock Paper Scissors ---")
    options = ("rock", "paper", "scissors")
    player_score = 0
    computer_score = 0

    for round_number in range(1, 4):
        print(f"\nRound {round_number}")

        # Choix du joueur, on redemande si ce n'est pas valide
        player = input("Rock, paper or scissors? ").strip().lower()
        while player not in options:
            player = input("Please type rock, paper or scissors: ").strip().lower()

        # Choix de l'ordinateur au hasard
        computer = random.choice(options)
        print(f"Computer chose {computer}.")

        if player == computer:
            print("Draw!")
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

    print(f"\nFinal score: you {player_score} - {computer_score} computer")
    if player_score > computer_score:
        print("You won the game!")
    elif player_score < computer_score:
        print("The computer won the game.")
    else:
        print("It's a tie.")


# ==========================================================
# Tâche 17 : Guess the Word
# ==========================================================

def guess_the_word():
    """Guess a hidden word; after each wrong try one more letter is shown."""
    print("\n--- Guess the Word ---")
    words = ("python", "variable", "function", "keyboard", "computer", "student")
    secret = random.choice(words)
    print(f"The word has {len(secret)} letters. You have 5 tries.")

    for attempt in range(1, 6):
        # Indice : on montre les premières lettres, le reste en tirets (ex : pyt___)
        hint = secret[:attempt] + "_" * (len(secret) - attempt)
        print(f"\nTry {attempt}/5   Hint: {hint}")
        guess = input("Your guess: ").strip().lower()

        if guess == secret:
            print(f"Well done! The word was '{secret}'.")
            return
        print("Wrong!")

    print(f"\nNo more tries. The word was '{secret}'.")


# ==========================================================
# Tâche 19 : Simple Hangman Game
# ==========================================================

def hangman():
    """Guess a hidden word one letter at a time, with 6 lives."""
    print("\n--- Hangman ---")
    words = ("python", "program", "loop", "string", "teacher", "project")
    secret = random.choice(words)
    tried = ""      # les lettres déjà proposées
    lives = 6

    while lives > 0:
        # Construire le mot affiché : la lettre si trouvée, sinon _
        display = ""
        for letter in secret:
            if letter in tried:
                display += letter + " "
            else:
                display += "_ "
        print(f"\nWord: {display}  Lives: {lives}")

        # Si plus aucun _ : toutes les lettres sont trouvées
        if "_" not in display:
            print(f"You win! The word was '{secret}'.")
            return

        letter = input("Choose a letter: ").strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            print("Type only one letter.")
        elif letter in tried:
            print("You already tried this letter.")
        elif letter in secret:
            tried += letter
            print("Good!")
        else:
            tried += letter
            lives -= 1
            print("Wrong letter!")

    print(f"\nGame over. The word was '{secret}'.")


