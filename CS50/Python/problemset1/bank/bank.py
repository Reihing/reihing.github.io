# In a file called bank.py, implement a program that prompts the user for a greeting. If the greeting starts with “hello”, output $0. 
# If the greeting starts with an “h” (but not “hello”), output $20. Otherwise, output $100. Ignore any leading whitespace in the user’s greeting, 
# and treat the user’s greeting case-insensitively.

greeting = input("Greeting: ")

greeting = greeting.strip()
greeting = greeting.lower()

print("Greeting: ",greeting)

index = greeting.find("hello") 
print("index:", index)

if greeting.find("hello") == 0:
    print("$0")

elif greeting.find("h", 0, 1) >= 0:
    print("$20")

else:
    print("$100")