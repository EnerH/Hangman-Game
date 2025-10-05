from random_word import RandomWords
import random

# Initialize the RandomWords object
r = RandomWords()

# Function to generate n random words
def get_random_words(n):
    return [r.get_random_word() for _ in range(n)]

# Choose a random word for the game
# Generate a pool of 10 words and pick one randomly
n = 10  # Number of random words to generate
word_pool = get_random_words(n)
word_to_guess = random.choice(word_pool) if word_pool else "default"  # Randomly pick one word
word_length = len(word_to_guess)
guesses_left = 6  # Number of incorrect guesses allowed
correct_guesses = set()  # Track correctly guessed letters
incorrect_guesses = set()  # Track incorrect guesses

# Game loop
while guesses_left > 0 and "_" in ["_" for letter in word_to_guess if letter not in correct_guesses]:
    # Display current state
    display_word = "".join(letter if letter in correct_guesses else "_" for letter in word_to_guess)
    print(f"\nWord: {display_word}")
    print(f"Guesses left: {guesses_left}")
    print(f"Incorrect guesses: {', '.join(sorted(incorrect_guesses))}")

    # Get player's guess
    guess = input("Guess a letter: ").lower()
    
    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter!")
        continue
    
    # Check if letter was already guessed
    if guess in correct_guesses or guess in incorrect_guesses:
        print("You already guessed that letter!")
        continue
    
    # Check if guess is correct
    if guess in word_to_guess:
        correct_guesses.add(guess)
        print(f"Good guess! '{guess}' is in the word.")
    else:
        incorrect_guesses.add(guess)
        guesses_left -= 1
        print(f"Wrong guess! '{guess}' is not in the word.")

# Game over
display_word = "".join(letter if letter in correct_guesses else "_" for letter in word_to_guess)
if guesses_left > 0:
    print(f"\nCongratulations! You guessed the word: {word_to_guess}")
else:
    print(f"\nGame Over! The word was: {word_to_guess}")