# Guess the Number Game

import time
import random

number = random.randint(1, 100)

def intro():
    print("\nMay I ask your name?")
    global name
    name = input()
    print()
    print(name + ", we are going to play a game. I am guessing a number between 1 and 100")
    
    if(number %2 == 0):
        x = 'even'
    else:
        x = 'odd'
    
    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead. Guess!")


def pick():
    guess_taken = 0
    
    while guess_taken < 6:
        time.sleep(.25)
        enter = input("Guess: ")
        
        try:
            guess = int(enter)
            
            if guess <= 100 and guess >= 1:
                guess_taken = guess_taken + 1
                
                if guess_taken < 6:
                    if guess < number:
                        print("The guess of the number is too low.")
                    if guess > number:
                        print("The guess of the number is too high.")
            
                    if guess != number:
                        time.sleep(.5)
                        print("Try Again")
            
                    if guess == number:
                        break
            
            if guess > 100 or guess < 1:
                print("The number is not in range!")
                time.sleep(.25)
                print("Please enter a number within the given range.")
                
        except:
            print("I don't think that " + enter + " is a number. Sorry.")
    
    if guess == number:
        guess_taken = str(guess_taken)
        print("Good job. {}! You guessed the number in {} guesses.".format(name, guess_taken))
    
    if guess != number:
        print("Nope. The number was " + str(number))


play_again = "yes"
while play_again == 'Yes' or play_again == 'yes' or play_again == 'Y':
    intro()
    pick()
    print("\nDo you want to play again?")
    play_again = input()