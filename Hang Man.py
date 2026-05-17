import os
import time
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class HangmanGame:
    def __init__(self):
        self.words_pool = ['hard', 'train', 'sudan', 'mindset']
        self.max_tries = 7
        self.hangman_art = [
            '''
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
=========''', 
            '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', 
            '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', 
            '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', 
            '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''', 
            '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''', 
            '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========='''
        ]
        self.reset_game()

    def reset_game(self):
        self.target_word = random.choice(self.words_pool)
        self.display_spaces = ['_'] * len(self.target_word)
        self.guessed_letters = set()
        self.remaining_tries = self.max_tries

    def play_round(self):
        clear_screen()
        print("=== HUSSAM HANGMAN GAME ===")
        print(self.hangman_art[self.max_tries - self.remaining_tries])
        print(f"\nWord: {' '.join(self.display_spaces)}")
        print(f"Guessed Letters: {', '.join(sorted(list(self.guessed_letters)))}")
        print(f"Remaining Tries: {self.remaining_tries}")
        print("===========================")

        user_input = input('Guess a letter (or type "quit" to exit): ').strip().lower()

        if user_input in ['quit', 'q']:
            return False

        if not user_input or len(user_input) != 1 or not user_input.isalpha():
            print('\n[!] Error: Please enter a single valid letter.')
            time.sleep(1.5)
            return True

        if user_input in self.guessed_letters:
            print(f'\n[!] You already guessed the letter "{user_input}"!')
            time.sleep(1.5)
            return True

        self.guessed_letters.add(user_input)

        if user_input in self.target_word:
            for position in range(len(self.target_word)):
                if self.target_word[position] == user_input:
                    self.display_spaces[position] = user_input
            print('\nGood guess! 🎉')
            time.sleep(1)
        else:
            self.remaining_tries -= 1
            print('\nWrong guess! 💔')
            time.sleep(1)

        if '_' not in self.display_spaces:
            clear_screen()
            print(self.hangman_art[self.max_tries - self.remaining_tries])
            print(f"\nThe word was: {self.target_word.upper()}")
            print('''
          **********
           YOU WIN
          **********''')
            return self.ask_to_play_again()

        if self.remaining_tries == 0:
            clear_screen()
            print(self.hangman_art[-1])
            print(f"\nGame Over! You lost. The word was: {self.target_word.upper()}")
            return self.ask_to_play_again()

        return True

    def ask_to_play_again(self):
        while True:
            choice = input('\nDo you want to play again (Yes/No)? ').strip().lower()
            if choice in ['yes', 'y']:
                self.reset_game()
                return True
            elif choice in ['no', 'n']:
                return False
            else:
                print('Please enter "Yes" or "No".')

    def start(self):
        playing = True
        while playing:
            playing = self.play_round()
        print('\nThank you for playing Hussam Game! Goodbye.')
        time.sleep(1.5)

if __name__ == "__main__":
    game = HangmanGame()
    game.start()
