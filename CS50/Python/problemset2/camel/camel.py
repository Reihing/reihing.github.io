# In a file called camel.py, implement a program that prompts the user for the name of a variable in camel case and 
# outputs the corresponding name in snake case. Assume that the user’s input will indeed be in camel case.


def main():
    
    camel_case = input("Enter a variable in Camel Case: ")
    
    if camel_case.upper():
        snake_case = camel_to_snake_case(camel_case)
    else:
       snake_case = camel_case

    print("CamelCase: ", camel_case)
    print("snake_case: ", snake_case)

def camel_to_snake_case(char_string):
   seperator = "_"
   res = ""
   for index in range(len(char_string)):
       if char_string[index].islower():
           res += char_string[index]  
          
       elif char_string[index].isupper():
        res += seperator + char_string[index].lower()

   return res
           
           
        
        

if __name__ == "__main__":
    main()