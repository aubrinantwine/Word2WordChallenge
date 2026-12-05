# Word to Word Challenge

A command-line word puzzle written in Python. You're given a random four-letter **start word** and a random four-letter **target word**. Change one letter at a time, making sure every step is a real word, to turn the start word into the target in as few attempts as possible.

## Example

```
Welcome! Lets see how many attempts it takes you to turn:
cold
into
warm

lets begin!

Which letter position do you want to change? 0
What letter do you want to change it to? c
```

Each valid move prints your current word, the target, and your attempt count. Once your word matches the target, the game ends and shows your total attempts.

## How to Play

1. The program picks two different random four-letter words from the word list.
2. Choose a letter position to change (`0`-`3`, where `0` is the first letter).
3. Enter the letter you want to put in that position.
4. If the new word is in the word list, the change is accepted and counts as one attempt. If not, you're asked to try again, and the attempt isn't counted.
5. Keep going until you reach the target word.

### Requirements

- Python 3.x
- A word list file with one word per line (included as `wordlist`)
- The program only uses Python's built-in `random` module.

## How It Works

- **Loading words:** The program reads the word list and keeps only the four-letter words.
- **Picking a puzzle:** It randomly selects a start and target word, repeating until the two are different.
- **Making a move:** The start word is stored as a list of characters so a single letter can be swapped easily. A copy of the word is edited and rebuilt into a string, then checked against the word list. The real word is only updated if the new word is valid.
- **Input validation:** Positions outside `0`-`3` and non-letter entries are rejected with a helpful message.
- **Winning:** After each valid move, the program compares the current word to the target and ends the game on a match.

## Project Structure

```
.
├── wordToWordChallenge.py   # main game script
├── wordlist                 # list of words used for validation and puzzle selection
└── README.md
```
