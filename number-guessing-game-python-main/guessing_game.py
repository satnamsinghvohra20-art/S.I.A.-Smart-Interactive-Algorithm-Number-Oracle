"""
Enhanced Python Number Guessing Game (Subfolder Wrapper).
Delegates to the main game engine.
"""

import sys
import os

# Point to parent directory for modules
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

try:
    from guessing_game import main
    if __name__ == "__main__":
        main()
except Exception as e:
    import random
    # Fallback to standalone script if invoked independently
    lowest_num = 1
    highest_num = 100
    answer = random.randint(lowest_num, highest_num)
    guesses = 0
    is_running = True
    print("Python number guessing game (Standalone Fallback)")
    print(f"select a number between {lowest_num} and {highest_num}")

    while is_running:
        guess = input("enter your guess: ")
        if guess.isdigit():
            guess = int(guess)
            guesses += 1
            if guess < lowest_num or guess > highest_num:
                print("that number is out of range")
                print(f"please select a number between {lowest_num} and {highest_num}")
            elif guess < answer:
                print("too low! try again")
            elif guess > answer:
                print("too high! try again")
            else:
                print(f"CORRECT! the answer was {answer}")
                print(f"Number of guesses:{guesses}")
                is_running = False
        else:
            print("invalid guess")