import random

words = ["python", "computer", "programming", "developer", "coding"]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("🎮 Welcome to Hangman Game!")

while wrong_guesses < max_attempts:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses, "/", max_attempts)

    if all(letter in guessed_letters for letter in word):
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
    else:
        print("❌ Wrong guess!")
        wrong_guesses += 1

else:
    print("\n😢 Game Over!")
    print("The word was:", word)