import random
import sys

# i wanted to use colorama to add fun color like in real wordle
from colorama import Fore, Style, init

# this turns on colorama autoreset so outputs will reset back to normal after each outut line
init(autoreset=True)

# make an empty list for words to be added to from the file
words = []

# read file wordle.txt and add words to words[]
with open("wordle.txt", "r") as f:
    words = f.read().splitlines()

# very simple function that picks a random word in words[]
def pick_word():
    word = random.choice(words)
    return word

# function to check a certain letter of a guess against a word, in this case the correct word
def in_position(guess, word, x):
    if guess[x] == word[x]:
        return True
    else:
        return False

# check if a certain letter in a guess is in the word
def in_word(guess, word, x):
    if guess[x] in word:
        return True
    else:
        return False

# ask player which mode they want to play
# beginner explains everything and what colors mean
# advanced just shows colored letters
# expert gives you five guesses
# i'm hoping to add more fun modes :)

answer = input("do you want to play on beginner, advanced mode, expert mode, or vizzini mode? \n \n-advanced mode removes extra formatting and unneeded info \n-expert mode gives you 5 guesses\n(b/a/e/v): ")
print("")

# beginner mode
if answer.strip().lower() == "b":
    # this function checks letter x of the guess against the word for greens, yellows, and wrong letters
    def check(guess, word, x):
        if in_position(guess, word, x):
            print(f"{Fore.GREEN}{Style.BRIGHT}{guess[x]}{Style.NORMAL} - right letter, right position")
        elif in_word(guess, word, x):
            print(f"{Fore.YELLOW}{Style.BRIGHT}{guess[x]}{Style.NORMAL} - right letter, wrong position")
        elif not in_word(guess, word, x):
            print(f"{guess[x]} - not in the word")
    
    print("welcome to wordle!")
    word = pick_word()
    word = word.strip().lower()
    for i in range(6):
        guess = input("enter a 5 letter word: ")
        guess = guess.strip().lower()

        # filtering to catch invalid input and give the player another chance
        while len(guess) != 5 or not guess.isalpha() or not guess in words:
            print("that is not a valid 5 letter word. please try again")
            print("")
            guess = input("enter a 5 letter word: ")

        # if they got it right
        # this can be triggered at any point
        if guess == word:
            print("")
            print("great job! you guessed the word :D")
            break

        # check each letter at a time
        for y in range(5):
            check(guess, word, y)
        print("")

        #guess counter because i kept losing track during testing
        print(f"you have {5 - i} guesses left")
        print("")

    # if they can't guess it, tell them what the word is 
    if guess != word:
        print(f"you have used up your guesses. the word was {word}")
        print("")
        print("try again next time!")


if answer.strip().lower() == "a":
    # this function checks letter x of the guess against the word for greens, yellows, and wrong letters
    def check(guess, word, x):
        if in_position(guess, word, x):
            print(f"{Fore.GREEN}{guess[x]}")
        elif in_word(guess, word, x):
            print(f"{Fore.YELLOW}{guess[x]}")
        elif not in_word(guess, word, x):
            print(f"{Style.DIM}{guess[x]}")
    
    print("welcome to wordle!")
    word = pick_word()
    word = word.strip().lower()
    for i in range(6):
            guess = input("enter a 5 letter word: ")
            guess = guess.strip().lower()
    
            # filtering to catch invalid input and give the player another chance
            while len(guess) != 5 or not guess.isalpha() or not guess in words:
                print("that is not a valid 5 letter word. please try again")
                print("")
                guess = input("enter a 5 letter word: ")
    
            # if they got it right
            # this can be triggered at any point
            if guess == word:
                print("")
                print("great job! you guessed the word :D")
                break
    
            # check each letter at a time
            for y in range(5):
                check(guess, word, y)
            print("")
    
            #guess counter because i kept losing track during testing
            print(f"you have {5 - i} guesses left")
            print("")
    
        # if they can't guess it, tell them what the word is 
    if guess != word:
            print(f"you have used up your guesses. the word was {word}")
            print("")
            print("try again next time!")


if answer.strip().lower() == "e":
    # this function checks letter x of the guess against the word for greens, yellows, and wrong letters
    def check(guess, word, x):
        if in_position(guess, word, x):
            print(f"{Fore.GREEN}{guess[x]}")
        elif in_word(guess, word, x):
            print(f"{Fore.YELLOW}{guess[x]}")
        elif not in_word(guess, word, x):
            print(f"{Style.DIM}{guess[x]}")
    
    print("welcome to wordle!")
    word = pick_word()
    word = word.strip().lower()
    for i in range(5):
        guess = input("enter a 5 letter word: ")
        guess = guess.strip().lower()

        # filtering to catch invalid input and give the player another chance
        while len(guess) != 5 or not guess.isalpha() or not guess in words:
            print("that is not a valid 5 letter word. please try again")
            print("")
            guess = input("enter a 5 letter word: ")

        # if they got it right
        # this can be triggered at any point
        if guess == word:
            print("")
            print("great job! you guessed the word :D")
            break

        # check each letter at a time
        for y in range(5):
            check(guess, word, y)
        print("")

        #guess counter because i kept losing track during testing
        print(f"you have {4 - i} guesses left")
        print("")

    # if they can't guess it, tell them what the word is 
    if guess != word:
        print(f"you have used up your guesses. the word was {word}")
        print("")
        print("try again next time!")

# vizzini mode
if answer.strip().lower() == "v":
    # this function checks letter x of the guess against the word for greens, yellows, and wrong letters
    def check(guess, word, x):
        if in_position(guess, word, x):
            print(f"{Fore.GREEN}{guess[x]}")
        elif in_word(guess, word, x):
            print(f"{Fore.YELLOW}{guess[x]}")
        elif not in_word(guess, word, x):
            print(f"{Style.DIM}{guess[x]}")
    
    print("(i challenge you to a battle of wits!)")
    princess = input("for the princess? (y/n)")
    if princess.strip().lower() != "y":
        sys.exit(0)
    else:
        death = input("to the death? (y/n)")
        if death.strip().lower() != "y":
            sys.exit(0)
        else:
            print("i accept!")
            print("*pours wine*")
    word = pick_word()
    word = word.strip().lower()
    for i in range(6):
            guess = input("enter a 5 letter word: ")
            guess = guess.strip().lower()
    
            # filtering to catch invalid input and give the player another chance
            while len(guess) != 5 or not guess.isalpha() or not guess in words:
                print("inconceivable! that is not a valid 5 letter word. try again")
                print("")
                guess = input("enter a 5 letter word: ")
    
            # if they got it right
            # this can be triggered at any point
            if guess == word:
                print("")
                print("INCONCIEVABLE! you guessed the word!")
                break
    
            # check each letter at a time
            for y in range(5):
                check(guess, word, y)
            print("")
    
            #guess counter because i kept losing track during testing
            print(f"you have {5 - i} guesses left!")
            print("")
    
        # if they can't guess it, tell them what the word is 
    if guess != word:
            print("haha you fool! you fell victim to one of the classic blunders - the most famous of which is 'never get involved in a land war in asia' - but only slightly less well-  known is this: 'never go in against a sicilian when death is on the line! mwahahahahaha!")
            print("")
            print(f"the word was {word}")
