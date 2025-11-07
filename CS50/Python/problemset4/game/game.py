# In a file called game.py, implement a program that:

#     Prompts the user for a level, 𝑛.
#     If the user does not input a positive integer, the program should prompt again.
#     Randomly generates an integer between 1 and 𝑛, inclusive, using the random module.
#     Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
#         If the guess is smaller than that integer, the program should output Too small! and prompt the user again.
#         If the guess is larger than that integer, the program should output Too large! and prompt the user again.
#         If the guess is the same as that integer, the program should output Just right! and exit.

import random

def main():
    level = -1
    guess = 0
    found = False
    while level < 1:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
    answer = random.randint(1, level)

    while not found:
        try:
            guess = int(input("Guess: "))
            if guess <= 0:
                raise ValueError
        except ValueError:
            continue


        if guess == answer:
            print("Just right!")
            found = True
        elif guess < answer:
            print("Too small!")
        elif guess > answer:
            print("Too large!")




if __name__ == "__main__":
    main()
