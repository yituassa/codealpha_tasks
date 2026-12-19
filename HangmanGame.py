#code alpha internship task 1

import random

# 5 predefined words (as required by the task)
WORDS = ["python", "keyboard", "developer", "internet", "function"]

MAX_WRONG = 6  # maximum number of incorrect guesses


def display_word(secret_word, guessed_letters):
    """Return the word with unguessed letters shown as underscores."""
    shown = []
    for letter in secret_word:
        if letter in guessed_letters:
            shown.append(letter)
        else:
            shown.append("_")
    return " ".join(shown)


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = []   # every letter the player has tried
    wrong_guesses = 0

    print("\n=== Welcome to Hangman! ===")
    print(f"The word has {len(secret_word)} letters. You may miss {MAX_WRONG} times.\n")

    while wrong_guesses < MAX_WRONG:
        print("Word:", display_word(secret_word, guessed_letters))
        print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "none")
        print(f"Wrong guesses left: {MAX_WRONG - wrong_guesses}")

        guess = input("Guess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly ONE letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

        # Win check: no underscores left
        if "_" not in display_word(secret_word, guessed_letters):
            print("Word:", secret_word)
            print("Congratulations, you won!")
            return

    print("Game over! You ran out of guesses.")
    print("The word was:", secret_word)


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
