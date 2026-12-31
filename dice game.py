import random

#print('\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518') # ● ┌ ─ ┐ │ └ ┘

#ASCII art
dice_art = {
    1: ("┌─────────┐", 
        "│         │", 
        "│    ●    │", 
        "│         │", 
        "└─────────┘"),
    2: ("┌─────────┐", 
        "│  ●      │", 
        "│         │", 
        "│      ●  │", 
        "└─────────┘"),
    3: ("┌─────────┐", 
        "│ ●       │", 
        "│    ●    │", 
        "│       ● │", 
        "└─────────┘"),
    4: ("┌─────────┐", 
        "│  ●   ●  │", 
        "│         │", 
        "│  ●   ●  │", 
        "└─────────┘"),
    5: ("┌─────────┐", 
        "│  ●   ●  │", 
        "│    ●    │", 
        "│  ●   ●  │", 
        "└─────────┘"),
    6: ("┌─────────┐", 
        "│  ●   ●  │", 
        "│  ●   ●  │", 
        "│  ●   ●  │", 
        "└─────────┘")
}

dice = []
total = 0
while True:
    try:
        num_of_dice = int(input("Enter the number of dice to roll. Max number is 5:  "))
        if num_of_dice > 5:
            print("I SAID 5 IS THE MAXIMUM...Please enter again.")
            continue
    except ValueError:
        print("Invalid input. Please try again.")
        continue
    else:
        print(f"You entered {num_of_dice}.")
        print('')
        break
for i in range(num_of_dice):
    dice.append(random.randint(1, 6))
print(f"The dice have been cast.\nDice: {dice}")
print('')

#vertical display
for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):
        print(line)

#horizontal display
print("---Horizontally---\n(which is harder)")
for line in range(5): #because 5 lines in tuple
    for die in dice: #for each rolled die
        print(dice_art.get(die)[line], end='')  
        #idk why but w/o end='' and print below, it doesn't display well
    print()

for die in dice:
    total += die
print(f"Total: {total}")