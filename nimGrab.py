# Rais Tefiku             10-09-2024
# Assignment 3

# This is the classic game of NIM - here called NIMGRAB!

import random
import sys

def printRules():
    print('''
Rules:
- Choose to play 2 player or 1 player.
- 20-25 sticks are placed.
- Each player takes turns to remove 1-3 sticks from the bunch.
- Whoever takes the last stick at the end loses.
''')

def twoplayer():
    numberOfSticks = random.randint(20, 25)

    while numberOfSticks > 0:
        print(f'\nItems Left: {numberOfSticks}' )
        print('| ' * numberOfSticks)

        player1 = int(input('Player 1, how many items do you want to take [1-3]?: '))
        while player1 != 1 and player1 != 2 and player1 != 3 or player1 > numberOfSticks:
            print('ERROR: Invalid choice. Please choose again')
            player1 = int(input('Player 1, how many items do you want to take [1-3]?: '))

        numberOfSticks -= player1
        if numberOfSticks == 0:
            print('\nPlayer 1 took the last item. Player 2 Wins!\n')
            break

        print(f'\nItems Left: {numberOfSticks}' )
        print('| ' * numberOfSticks)

        player2 = int(input('Player 2, how many items do you want to take [1-3]?: '))
        while player2 != 1 and player2 != 2 and player2 != 3 or player2 > numberOfSticks:
            print('ERROR: Invalid choice. Please choose again')
            player2 = int(input('Player 2, how many items do you want to take [1-3]?: '))

        numberOfSticks -= player2
        if numberOfSticks == 0:
            print('\nPlayer 2 took the last item. Player 1 Wins!\n')
            break

def singleplayer():
    numberOfSticks = random.randint(20, 25)

    while numberOfSticks > 0:
        print(f'Items Left: {numberOfSticks}' )
        print('| ' * numberOfSticks)
        
        playerchoice = int(input('How many items do you want to take [1-3]?: '))
        while playerchoice != 1 and playerchoice != 2 and playerchoice != 3 or playerchoice > numberOfSticks:
            print('ERROR: Invalid choice. Please choose again')
            playerchoice = int(input('How many items do you want to take [1-3]?: '))

        numberOfSticks -= playerchoice
        if numberOfSticks == 0:
            print('\nYou took the last item. Computer Wins!\n')
            break

        if numberOfSticks > 4:
            computerChoice = random.randint(1, 3)
        elif numberOfSticks == 4:
            computerChoice = 3
        elif numberOfSticks == 3:
            computerChoice = 2
        elif numberOfSticks == 2:
            computerChoice = 1
        elif numberOfSticks == 1:
            computerChoice = 1

        print(f'\nComputer Takes: {computerChoice}\n')

        numberOfSticks -= computerChoice
        if numberOfSticks == 0:
            print('Computer took the last item. Human wins!\n')
            break
        
def main():

    running = True

    print('NIMGRAB!\n')
    print('By: Rais Tefiku')
    print('[COM S 1270 4]\n')

    while running:
        selection = input('Do you want to [p]lay, read the [r]ules, or [q]uit?: ').lower()
        while selection != 'p' and selection != 'r' and selection != 'q':
            selection = input('Do you want to [p]lay, read the [r]ules, or [q]uit?: ').lower()
        
        if selection == 'p':
            players = input('Do you want to play against [h]uman or [c]omputer?: ').lower()
            while players != 'h' and players != 'c':
                players = input('Do you want to play against [h]uman or [c]omputer?: ').lower()

            if players == 'h':
                twoplayer()

            elif players == 'c':
                singleplayer()
            

        elif selection == 'r':
            printRules()

        elif selection == 'q':
            print('Goodbye!')
            running = False

        else:
            print('ERROR: Cataclysmic Happening! InitialChoice:', selection)
            sys.exit()

if __name__ == "__main__":
    main()