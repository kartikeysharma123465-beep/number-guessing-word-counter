import random
import string
from collections import Counter

best_score = 0  # best score across all games in this session


def play_game():
    """Number guessing game: 7 attempts, score drops 10 per wrong guess."""
    global best_score
    secret = random.randint(1, 100)  # picked once, before the loop
    attempts = 0
    score = 100
    won = False

    while attempts < 7:
        guess = input("Guess a number (1-100): ")

        # reject text, empty input and numbers outside 1-100
        if not guess.isdecimal() or not 1 <= int(guess) <= 100:
            print("Please enter a whole number between 1 and 100.")
            continue

        guess = int(guess)
        attempts += 1

        if guess == secret:
            print("Correct!")
            won = True
            break
        elif guess > secret:
            print("Too high")
        else:
            print("Too low")
        score -= 10  # wrong guess penalty

    if not won:
        score = 0
        print("You lost! The number was", secret)

    best_score = max(best_score, score)
    print("Attempts used:", attempts)
    print("Score:", score, "| Best score:", best_score)


def count_words():
    """Read sample.txt and show the 10 most common words."""
    try:
        with open("sample.txt", encoding="utf-8") as f:
            text = f.read().lower()
    except FileNotFoundError:
        print("File not found: sample.txt")
        return

    # remove punctuation, then split into words
    text = text.translate(str.maketrans("", "", string.punctuation))
    counts = Counter(text.split())

    if not counts:
        print("The file is empty.")
        return

    print("Total words:", sum(counts.values()))
    print("Unique words:", len(counts))
    for word, n in counts.most_common(10):
        print(f"{word:<15}{n:>5}")


# main menu
while True:
    print("\n1. Play the game")
    print("2. Count words in a file")
    print("3. Quit")
    choice = input("Enter your choice: ")

    if choice == "1":
        while True:
            play_game()
            again = input("Play again? (y/n): ").lower()
            if again != "y":
                break
    elif choice == "2":
        count_words()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2 or 3.")
