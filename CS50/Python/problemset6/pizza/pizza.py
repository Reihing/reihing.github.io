# In a file called pizza.py, implement a program that expects exactly one 
# command-line argument, the name (or path) of a CSV file in Pinocchio’s 
# format, and outputs a table formatted as ASCII art using tabulate, a 
# package on PyPI at pypi.org/project/tabulate. Format the table using the 
# library’s grid format. If the user does not specify exactly one command-line 
# argument, or if the specified file’s name does not end in .csv, or if the 
# specified file does not exist, the program should instead exit via sys.exit.


import sys 
import csv
from tabulate import tabulate   
    
def main():
    menu = []
    print (sys.argv[1])
    if len(sys.argv) == 1:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) == 2:     
        if sys.argv[1].endswith(".csv"):
            try:
                with open(sys.argv[1]) as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                         menu.append(row)
                    
                # print(menu)
                print(tabulate(menu, headers="keys", tablefmt="grid"))
                        
            except FileNotFoundError:
                sys.exit("File does not exist.") 
        else:
            sys.exit("Not a CSV File.")
    else:
        sys.exit("Too many command-line arguments.")  
        
        
        
        
if __name__ == "__main__":
    main()