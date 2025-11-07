# In a file called figlet.py, implement a program that:

#     Expects zero or two command-line arguments:
#         Zero if the user would like to output text in a random font.
#         Two if the user would like to output text in a specific font, in which case the first of the two should be -f or --font, and the second of the two should be the name of the font.
#     Prompts the user for a str of text.
#     Outputs that text in the desired font.

# If the user provides two command-line arguments and the first is not -f or --font or the second is not the name of a font, the program should exit via sys.exit with an error message.

from pyfiglet import Figlet
from pyfiglet import figlet_format
import random
import sys


figlet = Figlet()
figfonts = figlet.getFonts()
text = input("Input: ")
randomFont = random.choice(figlet.getFonts())



options = sys.argv[2:]

if options:
    flag = sys.argv[0] 
    font = sys.argv[1] 
    
    if flag == "-f" or "--font":
        if font in figfonts:
            figlet.setFont(font=font)
            print(figlet.renderText(text))
    else:
        print(f"Invalid usage")
        sys.exit() 

            
else: #no args
    figlet.setFont(font=randomFont)
    print(figlet.renderText(text))
  

# if options:
#     for option in options:
#         if option not in ("-f", "--first", "-s", "--second"):
#             print(f"ERROR: {option} not available!")
#             sys.exit()
        
#         for option in options:
#             if option == "-f" or option == "first":
#                 ...

#             if option == "-s" or option == "second":
#                 ...
# else:
#     ...#no args





