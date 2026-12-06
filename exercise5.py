# SNAKE WATER GUN

# Snake, Water and Gun is a variation of the children's game
# "rock-paper-scissors" where players use hand gestures to represent
# a snake, water, or a gun. The gun beats the snake, the water
# beats the gun, and the snake beats the water.Write a python
# program to create a Snake Water Gun game in python using
# if-else statements. Do not create any fancy GUI.
# Use proper functions to check for win.

# random.choice() randomly selects one item from the list.

import random

def check(comp, user):
    if comp==user:
        return 0
    elif (comp == 's' and user == 'w'):
        return -1
    elif (comp == 'w' and user == 'g'):
        return -1
    elif (comp == 'g' and user == 's'):
        return -1
    else:
        return 1

print("s. For snake")
print("w. For water")
print("g. For gun")

option = input("Enter your choice : ").lower()

computer = random.choice(["w","s","g"])

result = check(computer, option)
print(result)

if result == 1:
    print("You win!!!")
elif result == 0:
    print("Oops! It's a draw...")
else:
    print("You loose!!!")



