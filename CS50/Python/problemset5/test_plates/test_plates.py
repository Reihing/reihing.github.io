# In a file called plates.py, reimplement Vanity Plates from Problem Set 2, restructuring your code per the below, 
# wherein is_valid still expects a str as input and returns True if that str meets all requirements and False if 
# it does not, but main is only called if the value of __name__ is "__main__":

# def main():
#     ...
# def is_valid(s):
#     ...
# if __name__ == "__main__":
#     main()

# Then, in a file called test_plates.py, implement four or more functions that collectively test your implementation 
# of is_valid thoroughly, each of whose names should begin with test_ so that you can execute your tests with:

from plates import is_valid

def test_has_two_letters():
    assert is_valid("AR1234") == True
    assert is_valid("A12345") == False
    
def test_max_min_reqs():
    assert is_valid("A") == False
    assert is_valid("A1234567") == False
    
    
def test_num_reqs():
    assert is_valid("AR1C34") == False
    assert is_valid("AR234C") == False
    
def test_first_number_not_zero():
    assert is_valid("AR2300") == True
    assert is_valid("AR0340") == False
    
    