# Hangman Game (Python)

A simple yet interactive command-line implementation of the classic **Hangman** game. The program selects a random word from a predefined list, and the player must guess it letter by letter before the "hangman" is fully drawn.

## 🚀 Features
* **Random Word Selection**: Words are chosen randomly from a list.
* **ASCII Art Visuals**: Progressive hangman drawings based on remaining tries.
* **Input Validation**: Tracks guessed letters to prevent repeating the same mistake.
* **Screen Clearing**: Uses `os.system` to keep the console clean and readable.

## 🛠️ Technologies Used
* **Python 3.x**
* `random` module for word selection.
* `os` module for CLI management.

## 📖 How to Play
1. Run the script: `python hangman.py`
2. You will see blank spaces representing the letters of the word.
3. Guess one letter at a time.
4. You have **6 tries** before the game ends.
5. If you guess the word correctly, you win!

## 📝 Example Words in Game
The game currently includes words like: *Hard, Train, Sudan, Mindset.*
