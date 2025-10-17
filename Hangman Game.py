import random

def hangman():
    words = ["python", "code", "hangman", "game", "logic"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print(" Welcome to Hangman!")
    print("Guess the word:")
    print(" ".join(guessed))

    while attempts > 0 and "_" in guessed:
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in used_letters:
            print("You already guessed that letter.")
            continue

        used_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! You have {attempts} attempts left.")

        print("Word:", " ".join(guessed))
        print("Used letters:", ", ".join(used_letters))

    if "_" not in guessed:
        print(f"cCongrats! You guessed the word '{word}' correctly!")
    else:
        print(f"Game Over! The word was '{word}'.")

hangman()
