print("Rock, Paper, Scissors Game")
import random

options = ('rock', 'paper', 'scissors')
while True:
    computer_score = 0
    player_score = 0
    winning_score = 3
    while True:
        computer = random.choice(options)
        while True:
            player = input("Enter your choice (rock, paper, scissors):  ").lower()
            if player not in options:
                print("Please enter the words 'rock', 'paper' or 'scissors' exactly. Check for typos.")
                continue
            else:
                break
        print(f"Computer chose {computer}.")
        # i could have just written computer == player below, I'm crine...
        if (computer == 'rock' and player == 'rock') or (computer == 'paper' and player == 'paper') or (computer == 'scissors' and player == 'scissors'):
            print("This one's a tie!")
            print(f"---Current scores---\nYou: {player_score} | Computer: {computer_score}")
            print('')
        elif (computer == 'rock' and player == 'scissors') or (computer == 'paper' and player == 'rock') or (computer == 'scissors' and player == 'paper'):
            print(f"{computer} beats {player}!")
            print("Computer scores +1")
            computer_score += 1
            print(f"---Current scores---\nYou: {player_score} | Computer: {computer_score}")
            print('')
        else:
            print(f"{player} beats {computer}!")
            print("Player scores +1")
            player_score += 1
            print(f"---Current scores---\nYou: {player_score} | Computer: {computer_score}")
            print('')
        if computer_score == winning_score or player_score == winning_score:
            print("We have a winner!")
            print(f"Player: {player_score}\nComputer: {computer_score}")
            if computer_score > player_score:
                print("Computer wins!")
            else:
                print("congratulations! You win!")
            break
    while True:
        play_again = input("Do you want to play again?\nEnter y for yes and n for no:  ").lower()
        if play_again in ('y', 'n'):
            break
        print("Enter only 'y' or 'n'.")
    if play_again == 'n':
        print("Thanks for playing. See you next time. Goodbye!")
        print('')
        break
    print('')
    