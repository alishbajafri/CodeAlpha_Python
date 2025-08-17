import random
import os

HANGMAN_PICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

def play_game():
    words = {
        "Animal": "elephant",
        "Fruit": "mango",
        "Country": "pakistan",
        "Sport": "cricket",
        "Technology": "python"
    }

    category, word = random.choice(list(words.items()))
    guessed = ["_"] * len(word)
    attempts = 6
    guessed_letters = []

    os.system("cls" if os.name == "nt" else "clear")  # Clear screen
    print("=" * 45)
    print("   🎮 Welcome to Console-Based Hangman Game 🎮")
    print("=" * 45)
    print(f"Hint: {category}")
    print(HANGMAN_PICS[0])
    print("Word:", " ".join(guessed))

    while attempts > 0 and "_" in guessed:
        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already tried that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
            print("Good guess!")
        else:
            attempts -= 1
            print("Wrong guess!")
        
        print(HANGMAN_PICS[6 - attempts])
        print("Word:", " ".join(guessed))
        print("Guessed letters:", ", ".join(guessed_letters))
        print(f"Attempts left: {attempts}")

    if "_" not in guessed:
        print(f"\n🎉 Congratulations! You guessed the word: {word}")
    else:
        print(f"\n💀 Game Over! The word was: {word}")

def hangman():
    while True:
        play_game()
        again = input("\nDo you want to play again? if yes then press y: ").strip().lower()
        if again != "y":
            print("\n👋 Thanks for playing Hangman! Goodbye!")
            break

hangman()
