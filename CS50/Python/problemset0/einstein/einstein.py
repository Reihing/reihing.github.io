# In a file called einstein.py, implement a program in Python that prompts the user for mass as an integer (in kilograms) and 
# then outputs the equivalent number of Joules as an integer. Assume that the user will input an integer.


C = 300000000

def einstein(mass): # E = m * c squared
    return pow(C, 2) * mass


def main():
    m = int(input("Enter Mass(kg): "))
    print ("Energy = ", einstein(m), "Joules")


main()