import sys
import csv
from tabulate import tabulate



menu = []    
with open("regular.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        menu.append(row)
    
print(menu)
print()
print(tabulate(menu, headers="keys", tablefmt="grid"))
    
    
    