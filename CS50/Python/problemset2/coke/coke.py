# Suppose that a machine sells bottles of Coca-Cola (Coke) for 50 cents and only accepts coins in these denominations:
# 25 cents, 10 cents, and 5 cents.

# In a file called coke.py, implement a program that prompts the user to insert a coin, one at a time, each time informing
# the user of the amount due. Once the user has inputted at least 50 cents, output how many cents in change the user is owed.
# Assume that the user will only input integers, and ignore any integer that isn’t an accepted denomination.

# Suppose that a machine sells bottles of Coca-Cola (Coke) for 50 cents and only accepts coins in these denominations:
# 25 cents, 10 cents, and 5 cents.

# In a file called coke.py, implement a program that prompts the user to insert a coin, one at a time, each time informing
# the user of the amount due. Once the user has inputted at least 50 cents, output how many cents in change the user is owed.
# Assume that the user will only input integers, and ignore any integer that isn’t an accepted denomination.


def main():
    amt_due = 50
    coins_inserted = 0
    denominations = [5, 10, 25]
    while coins_inserted < amt_due:
        print("Amount Due:", amt_due - coins_inserted)
        coin = int(input("Insert Coin: "))
        if coin in denominations:
            coins_inserted += coin
    print("Change Owed:", coins_inserted - amt_due)



if __name__ == "__main__":
    main()
