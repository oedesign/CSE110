import random  # Import the random module to generate random numbers

continuePlaying = 'yes'  # Variable to control the main game loop

# Main game loop
while continuePlaying == 'yes':
    secretNumber = random.randint(1, 100)  # Generate a random secret number between 1 and 100
    
    guessNumber = -1  # Initialize guessNumber to a value that can't be correct
    guessCount = 0    # Initialize guess counter

    # Loop until the user guesses the secret number
    while guessNumber != secretNumber:
        guessNumber = int(input('What is your guess? '))  # Get user's guess
        guessCount += 1  # Increment guess counter

        # Give feedback based on the guess
        if guessNumber < secretNumber:
            print('The secret number is higher')
        elif guessNumber > secretNumber:
            print('The secret number is lower')
        else:
            print('You guessed it!')  # Correct guess

    print(f'It took you {guessCount} guesses')  # Show number of guesses
    continuePlaying = input('Do you want to play again? (yes/no): ').lower()  # Ask to play again

print('Thank you for playing, goodbye!')  # Exit message
