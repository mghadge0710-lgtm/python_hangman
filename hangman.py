import random

def hangman():
    print("🎯 Welcome to Hangman!")
    words = ['python', 'hangman', 'developer', 'alpha', 'project']
    word_to_guess = random.choice(words).lower()
    guessed_letters = []
    tries = 6

    display_word = ["_" for _ in word_to_guess]

    while tries > 0 and "_" in display_word:
        print("\nCurrent Word:", " ".join(display_word))
        print(f"Tries left: {tries}")
        guess = input("🔤 Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("🚫 Invalid input. Enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⛔ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word_to_guess:
            print("✅ Good guess!")
            for i, letter in enumerate(word_to_guess):
                if letter == guess:
                    display_word[i] = guess
        else:
            print("❌ Wrong guess!")
            tries -= 1

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word_to_guess)
    else:
        print("\n💀 Game Over! The word was:", word_to_guess)

# Run the game
if __name__ == "__main__":
    hangman()
