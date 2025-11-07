# In a file called figlet.py, implement a program that:

#     Expects zero or two command-line arguments:
#         Zero if the user would like to output text in a random font.
#         Two if the user would like to output text in a specific font, in which case the first of the two should be -f or --font, and the second of the two should be the name of the font.
#     Prompts the user for a str of text.
#     Outputs that text in the desired font.

# If the user provides two command-line arguments and the first is not -f or --font or the second is not the name of a font, the program should exit via sys.exit with an error message.

from pyfiglet import Figlet
import random
import sys


def main():
    figlet = Figlet()
    fig_fonts=figlet.getFonts()

    if len(sys.argv) == 1:
        random_font = random.choice(fig_fonts)
        figlet.setFont(font=random_font)
    elif len(sys.argv) == 3:
        flag = sys.argv[1]
        font = sys.argv[2]
        if flag =='-f' or flag =='--font':
            fig_font = font
            if fig_font not in fig_fonts:
                sys.exit('Invalid usage')
            figlet.setFont(font=fig_font)
        else:
            sys.exit('Invalid usage')
    else:
        sys.exit('Invalid usage')
    text = input('Input: ')
    print(figlet.renderText(text))


if __name__ == "__main__":
    main()

    


