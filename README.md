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
  - All possible guesses and answers come from a list containing 2309 possible words
- Guess counter that tells you how many guesses you have left
- If you win, it will end the program
- If you lose, it tells you the word and then ends the program
- You can see previous guesses and clues
- Playable in terminal
- Can play as many times as you want

## How to Build

### Materials Needed

1. Computer
   - Needs to be able to open and run Python in Terminal
2. That's it :D

### Writing the Code

Ensure `colorama` is installed and working.
Create a program `wordle.py`:

```
