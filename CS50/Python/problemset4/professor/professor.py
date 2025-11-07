# In a file called professor.py, implement a program that:

# Prompts the user for a level,
# If the user does not input 1, 2, or 3, the program should prompt again.
# Randomly generates ten (10) math problems formatted as X + Y = , wherein each of X and Y is a non-negative integer with 𝑛
# digits. No need to support operations other than addition (+).

# Note: The order in which you generate x and y matters. Your program should generate random numbers in x, y pairs to simulate 
# generating one math question at a time (e.g., x0 with y0, x1 with y1, and so on).

# Prompts the user to solve each of those problems. If an answer is not correct (or not even a number), the program should 
# output EEE and prompt the user again, allowing the user up to three tries in total for that problem. If the user has still 
# not answered correctly after three tries, the program should output the correct answer.
# The program should ultimately output the user’s score: the number of correct answers out of 10.

# Structure your program as follows, wherein get_level prompts (and, if need be, re-prompts) the user for a level and returns 
# 1, 2, or 3, and generate_integer returns a single randomly generated non-negative integer with level digits or raises a ValueError if level is not 1, 2, or 3:

# import random


# def main():
    
#     answer = -1    
#     level = get_level()
#     score = 0
    
    
#     for i in range(10):   
#         x = generate_integer(level)
#         y = generate_integer(level)   
#         tries = 3
#         # print(f"{x} + {y} = ", x+y)
#         # score += 1
#         while answer != x + y:   
#             while tries > 0:                
#                 try:
#                     answer = int(input(f"{x} + {y} = "))
#                     if answer != x + y:
#                         tries -= 1
#                         print("EEE")
                    
#                 except:
#                     tries -= 1
#                     print("EEE")
#                     continue
            
#             if tries == 0:
#                 print(f"{x} + {y} = {x+y}")
#             break
        
#         score += 1
#     print("Score: ", score)
    
    

# def get_level():       
#     while True:
#         try:
#             level = int(input("Level: "))
#             if 1 <= level <= 3:
#                 return level    
#                 break
                             
#         except ValueError:
#             continue
        
        


# def generate_integer(level):           
    
#     if level == 1:
#         return random.randint(0,9)
#     elif level == 2:
#        return random.randint(10,99)
#     else:
#        return random.randint(100,999)
    
    
    
    


# if __name__ == "__main__":
#     main()

import random

def main():

    level = get_level()
    score = 0

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)

        
        answer = 0

        for i in range(4):
            if i == 3:
                print(x, '+', y, '=', ans)
                break

            print(x, '+', y, '= ')
            answer = input()
            if answer!=x + y:
                print('EEE')
            else:
                score+=1
                break

    print('Score: ', score)

def get_level():
    while True:
        try:
            level = int(input('Level: '))
          
            if 0 < level and level < 4:
                return level
            else:
                raise Exception
        except:
            pass


def generate_integer(level):
    if level == 1:
        return random.randint(0,9)
    elif level == 2:
        return random.randint(10,99)
    else:
        return random.randint(100,999)

if __name__ == "__main__":
    main()
