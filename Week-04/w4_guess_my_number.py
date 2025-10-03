keep_playing = "yes"

while keep_playing == "yes":
    secret_number = 57

    guess_count = 0

    # guess = int(input("Guess the number? "))

    guess = -1

    question = ""

    while guess != secret_number:
        if guess < 57:
            print(" The secret number is higher")
            guess = int(input("Guess the number? "))

            guess_count = guess_count + 1

        elif guess > 57:
            print(" The secret number is Lower")
            # guess = int(input("Guess the number? "))

    else:
        print(" You guessed it")
    print(f"It took you {guess_count} guesses")

    keep_playing = input("Would you like to play again? ").lower()