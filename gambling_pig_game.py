'''let's go gambling!!!!!'''
'''PIG game tutorial by Tech with Tim'''

import random

def roll():
    min = 1
    max = 6
    random_roll = random.randint(min, max)
    return random_roll

while True:
    players = input("Enter number of players(between 2 and 5): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 5:
            print(players, "players will participate in the game.")
            break
        else:
            print("Only 2 to 5 players are allowed. Please try again.")
    else:
        print("Invalid input. Please enter a number and try again.")

max_score = 100
player_scores = [0 for _ in range(players)]

while max(player_scores) < max_score:
    for i in range(players):
        print(f"\nPlayer {i+1}'s turn has started\n")
        curr_score = 0

        while True:
            choice = input("Wanna roll? ('y' for Roll and 'n' for Fold): ")
            if choice.lower() == 'n' or choice.lower() != 'y':
                break
            value = roll()
            if value == 1:
                curr_score = 0
                print("You rolled a 1! Now you're back to 0...")
                break
            else:
                curr_score += value
                print(f'You rolled a {value}!')
            print("Your score is", curr_score)
        player_scores[i] += curr_score
        print(f"The current total score for player {i+1} is {player_scores[i]}")
    
        
        if max(player_scores) >= max_score:
            break

print("The game is over!")
for i, score in enumerate(player_scores, start=1):
    print(f"Player {i} scored a total of {score}.")
max_idx = player_scores.index(max(player_scores))
winner = max_idx + 1
print(f"The winner is player {winner}!")
