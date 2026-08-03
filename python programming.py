import random

# 1. Small list of 5 predefined words
words = ["python", "hangman", "codealpha", "intern", "computer"]
word_to_guess = random.choice(words)

guessed_word = ["_"] * len(word_to_guess)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses allowed.\n")

# 2. Main game loop
while incorrect_guesses < max_incorrect and "_" in guessed_word:
    print("Word:", " ".join(guessed_word))
    print("Guessed letters:", ", ".join(guessed_letters))
    
    guess = input("Enter a letter: ").lower()

    # 3. Input validation
    if len(guess)!= 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.\n")
        continue
    
    if guess in guessed_letters:
        print("You already guessed that letter. Try again.\n")
        continue

    guessed_letters.append(guess)

    # 4. Check guess
    if guess in word_to_guess:
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                guessed_word[i] = guess
        print("Good guess!\n")
    else:
        incorrect_guesses += 1
        print(f"Wrong guess! Incorrect guesses left: {max_incorrect - incorrect_guesses}\n")

# 5. Result
if "_" not in guessed_word:
    print("🎉 Congratulations! You guessed the word:", word_to_guess)
else:
    print("💀 Game Over! The word was:", word_to_guess)