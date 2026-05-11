import random

# List of predefined words
words = ["python", "java", "apple", "tiger", "cloud"]

# Randomly choose a word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("🎮 Welcome to Hangman Game!")

# Game loop
while wrong_guesses < max_attempts:

    # Display the word with underscores
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if the player has guessed the word
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one alphabet.")
        continue

    # Check if letter already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    # Add guess to list
    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("✅ Correct guess!")
    else:
        wrong_guesses += 1
        remaining = max_attempts - wrong_guesses
        print("❌ Wrong guess! Attempts left:", remaining)

# If player loses
if wrong_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)
    
    