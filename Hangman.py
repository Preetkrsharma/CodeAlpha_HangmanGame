import random

# List of predefined words
words = ["python", "computer", "programming", "developer", "keyboard"]

# Select a random word
word = random.choice(words)

# Store correctly guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
incorrect_guesses = 0
max_incorrect_guesses = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.\n")

# Main game loop
while incorrect_guesses < max_incorrect_guesses:

    # Display the word with guessed letters
    displayed_word = ""

    for letter in word:
        if letter in guessed_letters:
            displayed_word += letter + " "
        else:
            displayed_word += "_ "

    print("Word:", displayed_word)

    # Check if the player has guessed the complete word
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You guessed the word!")
        print("The word was:", word)
        break

    # Get user's guess
    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.\n")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.\n")
        continue

    # Add the guess to the guessed letters
    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in word:
        print("Correct guess!\n")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Incorrect guesses:", incorrect_guesses, "/", max_incorrect_guesses)
        print()

# If player reaches 6 incorrect guesses
if incorrect_guesses == max_incorrect_guesses:
    print("\nGame Over!")
    print("The word was:", word)