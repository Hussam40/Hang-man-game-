import random
import os
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

hangman = ['''
  +---+
      |
      |
      |
      |
      |
=========''',
    
    '''
  +---+
  |   |
      |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

clear_screen()
words = ['hard', 'train', 'sudan', 'mindset']
random_word = random.choice(words)
spaces = ['_'] * len(random_word)

gussed_letters = []
tries = 6

print(' '.join(spaces))
print(hangman[0])


while '_' in spaces and tries > 0:
    user_guess = input('Guess a letter please: ').lower()
    if user_guess in gussed_letters:

        print('You already guessed this letter!')
        print(f'You have {tries} more tries')
        continue

    gussed_letters += user_guess

    if user_guess not in random_word:

        tries -= 1
        print(hangman[6 - tries])
        print(f'You have {tries} more tries')

    else:
        for position in range(len(random_word)):
            if random_word[position] == user_guess:
                spaces[position] = user_guess

    print(' '.join(spaces))
    print(f'\nYou have {tries} more tries')
   

if tries == 0:
    print(f'On no, you lost: {hangman[-1]}')

else:
    print('''
          **********
           YOU WIN
          *********''')


