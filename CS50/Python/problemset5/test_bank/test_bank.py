# In a file called bank.py, reimplement Home Federal Savings Bank from Problem Set 1, restructuring your code per 
# the below, wherein value expects a str as input and returns an int, namely 0 if that str starts with “hello”, 
# 20 if that str starts with an “h” (but not “hello”), or 100 otherwise, treating the str case-insensitively. 
# You can assume that the string passed to the value function will not contain any leading spaces. 
# Only main should call print.
# Then, in a file called test_bank.py, implement three or more functions that collectively test your implementation 
# of value thoroughly, each of whose names should begin with test_ so that you can execute your tests with:
# pytest test_bank.py
from bank import value

def test_bank_hello():
    assert value("hello") == "$0"
    assert value("Hello") == "$0"
    assert value("HELLO") == "$0"
    
def test_bank_starts_with_h():
    assert value("hola") == "$20"
    assert value("hellp") == "$20"
    
def test_bank_anything_else():
    assert value("goodbye") == "$100"
    assert value("ahello") == "$100"
    assert value("IDIOT") == "$100"
    