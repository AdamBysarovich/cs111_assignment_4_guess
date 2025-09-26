# random number generator


import random

def main():
    # Generate the secret number between 1 and 100 (inclusive)
    secret_number = random.randint(1, 100)

    # Counter for how many valid guesses the user has made
    attempts = 0

    # Welcome message / instructions for the user
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("Try to guess it. Type 'quit' or 'exit' anytime to stop.\n")

    # Loop until the user guesses the number or quits
    while True:
        user_input = input("Enter your guess (1-100): ").strip()

        # Allow the user to quit early
        if user_input.lower() in ("quit", "exit"):
            print(f"You chose to quit. The number was {secret_number}. Goodbye!")
            break

        # Validate that the input is an integer
        try:
            guess = int(user_input)
        except ValueError:
            # Not an integer — give a helpful message and continue the loop
            print("That's not a valid whole number. Please enter an integer between 1 and 100.\n")
            continue

        # Count this as an attempt (only for integer inputs)
        attempts += 1

        # Check range and give feedback if outside 1-100
        if guess < 1 or guess > 100:
            print("Please guess a number between 1 and 100.\n")
            continue

        # Give feedback: too low, too high, or correct
        if guess < secret_number:
            print("Too low. Try again.\n")
        elif guess > secret_number:
            print("Too high. Try again.\n")
        else:
            # Correct guess — congratulate and show number of attempts
            print(f"Congratulations! You guessed the number {secret_number} correctly.")
            print(f"It took you {attempts} attempt{'s' if attempts != 1 else ''}.")
            break

if __name__ == "__main__":
    main()