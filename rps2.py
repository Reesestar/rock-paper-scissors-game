import sys
import random
from enum import Enum

def play_rps():
    class RPS(Enum):
        ROCK = 1
        PAPER = 2
        SCISSORS = 3

    playerchoice = input('\nEnter: \n1 for Rock, \n2 for Paper or \n3 for Scissors:\n')

    if playerchoice not in ['1','2','3']:
        print('You must enter 1, 2 or 3')
        return play_rps()
    
    player = int(playerchoice)
    computerchoice = random.choice('123')
    computer = int(computerchoice)

    pchoice = RPS(player)
    cchoice = RPS(computer)

    print(f'\nYou choose {pchoice.name}')
    print(f'\nComputer chose {cchoice.name}\n')

    if player == computer:
        print('It is a Tie')
    elif player == 1 and computer == 2:
        print('Computer Win!')
    elif player == 1 and computer == 3:
        print('You Win!')
    elif player == 2 and computer == 1:
        print('You Win!')
    elif player == 2 and computer == 3:
        print('Computer Win!')
    elif player == 3 and computer == 1:
        print('Computer Win!')
    elif player == 3 and computer == 2:
        print('You Win!')
    
    playagain = input('\nWould you like to Play again?\nType "y" for Yes and "q" for Quit\n: ')

    while True:
        if playagain.lower() not in ['y','q']:
            continue 
        else:
            break 

    if playagain.lower() == 'y':
        return play_rps()
    else:
        print('\nThank you for Playing! the game has now ended.')
        sys.exit('Bye!')
play_rps()