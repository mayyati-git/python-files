import random

low = 1
high = 50

while True:
    ans = random.randint(low, high)
    guesses = 0
    max_guesses = 7
    print('')
    print('---------- May"s Project -----------')
    print("------- Number guessing game -------")

    while guesses < max_guesses:
        try:
            guess = int(input(
                f"Guess a number between {low} and {high}.\n"
                f"You have {max_guesses - guesses} chance(s) left.\nYour guess: "
            ))
        except ValueError:
            print("Your guess must be an integer.")
            print('')
            continue

        if guess < low or guess > high:
            print(f"Your guess should not be less than {low} or greater than {high}.")
            print('')
            continue
        else:
            if guess == ans:
                print("Congratulations! Your guess is correct")
                break
            elif guess < ans:
                print("Wrong! You should go higher.")
                guesses += 1
                print('')
            else:
                print("Wrong! You should go lower.")
                guesses += 1
                print('')
        if guesses == max_guesses:
            print(f"Game over! You've run out of guesses.\nThe correct answer was {ans}.")
            break
    print("-------------------------------")
    while True:
        choice = input("Do you want to play again? y or n:  ").strip().lower()
        if choice in ('y', 'n'):
            break
        print("Enter only y or n.")
    if choice == 'n':
        print("Thanks for playing. Goodbye!")
        break