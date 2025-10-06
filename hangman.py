import random

words_with_clues = {
    "python": "A popular programming language 🐍",
    "code": "What programmers write 💻",
    "alpha": "The first letter of the Greek alphabet 🇬🇷",
    "internship": "A learning experience in a company 👩‍💻",
    "task": "An assigned piece of work 📋"
}

# Shuffle the words so they don’t repeat
word_list = list(words_with_clues.items())
random.shuffle(word_list)

for word, clue in word_list:
    guessed = ["_"] * len(word)
    attempts = 6

    print("\n🎮 New Round of Hangman!")
    print("Hint:", clue)

    while attempts > 0 and "_" in guessed:
        print(" ".join(guessed))
        guess = input("Enter a letter or guess the full word: ").lower()

        if len(guess) > 1:  # full word guess
            if guess == word:
                guessed = list(word)
                break
            else:
                attempts -= 1
                print(f"❌ Wrong word! Attempts left: {attempts}")
        else:  # single letter guess
            if guess in word:
                for i, ch in enumerate(word):
                    if ch == guess:
                        guessed[i] = guess
            else:
                attempts -= 1
                print(f"❌ Wrong letter! Attempts left: {attempts}")

    if "_" not in guessed:
        print("🎉 You win! The word was:", word)
    else:
        print("😢 You lost! The word was:", word)
        print("Hint was:", clue)

