# In Massachusetts, home to Harvard University, it’s possible to request a vanity license plate for your car, with your choice of 
# letters and numbers instead of random ones. Among the requirements, though, are:

#     “All vanity plates must start with at least two letters.”
#     “… vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
#     “Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … 
# vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”
#     “No periods, spaces, or punctuation marks are allowed.”

# In plates.py, implement a program that prompts the user for a vanity plate and then output Valid if meets all of the requirements 
# or Invalid if it does not. Assume that any letters in the user’s input will be uppercase. Structure your program per the below, 
# wherein is_valid returns True if s meets all requirements and False if it does not. Assume that s will be a str. You’re welcome 
# to implement additional functions for is_valid to call (e.g., one function per requirement).

def main():
    vanity_plate = input("Plate: ")
   
    if is_valid(vanity_plate):
        print("Valid")
    else:
        print("Invalid")
    
                

def is_valid(inp_str):    
    if has_two_letters(inp_str):
        if max_min_reqs(inp_str):           
            if num_reqs(inp_str) or inp_str.isalpha():
                return True
            else:
                return False
        else:
            return False
    else:
        return False
    
         
def has_two_letters(inp_str):
    if inp_str[:2].isalpha():
        return True
    else:
        return False



def max_min_reqs(inp_str):    
    if len(inp_str) >= 2 and len(inp_str) <= 6:             
        return True
    else:        
        return False        


def num_reqs(inp_str):    
    digit_str = ""                
    for index in range(len(inp_str)):
        if inp_str[index].isdigit(): 
            digit_str = inp_str[index:]
            if (digit_str.isdigit() and digit_str[0] != "0"):
                return True
            else:
                return False
                            
                
        

if __name__ == "__main__":
    main()