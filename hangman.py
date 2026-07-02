import random

def play_hangman():
    # 1. Use a small list of 5 predefined words
    words = ["python", "developer", "variable", "string", "loop"]
    word_to_guess = random.choice(words)
    
    guessed_letters = []
    incorrect_guesses = 0
    # 2. Limit incorrect guesses to 6
    max_incorrect = 6 

    print("Welcome to Hangman!")

    while incorrect_guesses < max_incorrect:
        # Display the current state of the word
        display_word = ""
        for letter in word_to_guess:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print(f"\nWord: {display_word.strip()}")

        # Check if the player has won
        if "_" not in display_word:
            print("Congratulations! You guessed the word!")
            break

        # 3. Basic console input/output
        guess = input("Guess a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Check if the guess is correct using if-else
        if guess in word_to_guess:
            print("Correct!")
        else:
            incorrect_guesses += 1
            print(f"Incorrect! You have {max_incorrect - incorrect_guesses} guesses left.")

    # Check for loss
    if incorrect_guesses == max_incorrect:
        print(f"\nGame Over! The word was: '{word_to_guess}'")

if __name__ == "__main__":
    play_hangman()