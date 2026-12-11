
import random

# List of 5 predefined words
words = ["python", "computer", "program", "developer", "coding"]

# Select a random word
secret_word = random.choice(words)

# Game variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("=" * 40)
print("       WELCOME TO HANGMAN GAME")
print("=" * 40)

print("\nGuess the hidden word one letter at a time.")
print("You have", max_attempts, "incorrect guesses allowed.")

# Main game loop
while incorrect_guesses < max_attempts:

    # Display the current word progress
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:",
          max_attempts - incorrect_guesses)

    # Check whether the player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        print("The correct word was:", secret_word)
        break

    # Get user input
    guess = input("\nEnter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid alphabet.")
        continue

    # Check whether the letter was already guessed
    if guess in guessed_letters:
        print("You have already guessed that letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

# Check losing condition
if incorrect_guesses == max_attempts:
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
print("=" * 40)
