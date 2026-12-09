# Wordle
This project allows you to play Wordle in your terminal. 

<img width="580" height="912" alt="image" src="https://github.com/user-attachments/assets/8315c57e-62b0-4420-b834-9dddad59bd1a" />

## Overview + Features

- Color coding similar to actual Wordle 
  - Yellow = right letter, wrong position
  - Green = correct letter and position
  - Standard color = the letter is not in the word
- Filtering to catch invalid guesses
- Randomly generated word every game
  - All possible guesses and answers come from a list containing over 2300 possible words
- Guess counter that tells you how many guesses you have left
- Beginner, advanced, and expert modes
- If you win, it will end the program
- If you lose, it tells you the word before ending the program
- You can see previous guesses and clues
- Playable in terminal

## Wordle Rules:

### The goal of the game is to guess a mystery 5-letter word within 6 guesses (5 in expert mode) using clues.

### 1. Guess a valid 5-letter word
  - No proper nouns
  - No abbreviations (such as "ASAP")
    - (actually, "ASAP" isn't even 5 letters, so why would you even guess it?)
  - No non-English words
  - No random letter combinations that aren't words (such as "XYDBZ")
  - Some words may not be in the dictionary. If they aren't and they should be, please let me know!
    
### 2. Read the color clues
  - If the letter is green, it is in the correct spot
  - If the letter is yellow, it is in the word, but not in that spot
  - If the letter stays white, it is not in the word.

### 3. Guess again!
  - You can use up to 6 guesses total (5 in expert mode).
  - Keep guessing to narrow down your options!

### Stuff this game does not involve:
- No timer
- No opportunity for bonus rounds
- No points

## How to Build

### Materials Needed

1. Computer
   - Needs to be able to create, open and run Python programs
2. That's it :D

### Writing the Code

Ensure `colorama` is installed and working.
Create a program `wordle.py`:

```
