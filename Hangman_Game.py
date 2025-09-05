import random

# Predefined word list
words = ["python", "hangman", "program", "simple", "random"]

# Choose a random word
word = random.choice(words)
word_letters = list(word)   # turn into list for checking
guessed = ["_"] * len(word) # display underscores for unguessed letters
attempts = 6                # max wrong guesses
used_letters = []           # track guessed letters

print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have", attempts, "incorrect guesses allowed.\n")

# Main game loop
while attempts > 0 and "_" in guessed:
    print("Word:", " ".join(guessed))
    print("Used letters:", " ".join(used_letters))
    guess = input("Enter a letter: ").lower()

    # Check for valid input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single alphabet letter.\n")
        continue

    if guess in used_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    used_letters.append(guess)

    if guess in word_letters:
        print("✅ Good guess!\n")
        # Reveal the guessed letters
        for i, letter in enumerate(word_letters):
            if letter == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print("❌ Wrong guess! Attempts left:", attempts, "\n")

# Game outcome
if "_" not in guessed:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)
