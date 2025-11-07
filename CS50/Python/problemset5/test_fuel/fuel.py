# Fuel gauges indicate, often with fractions, just how much fuel is in a tank. For instance 1/4 indicates 
# that a tank is 25% full, 1/2 indicates that a tank is 50% full, and 3/4 indicates that a tank is 75% full.

# In a file called fuel.py, implement a program that prompts the user for a fraction, formatted as X/Y, 
# wherein each of X and Y is a positive integer, and then outputs, as a percentage rounded to the nearest 
# integer, how much fuel is in the tank. If, though, 1% or less remains, output E instead to indicate that 
# the tank is essentially empty. And if 99% or more remains, output F instead to indicate that the tank 
# is essentially full.

# If, though, X or Y is not an integer, X is greater than Y, or Y is 0, instead prompt the user again. 
# (It is not necessary for Y to be 4.) Be sure to catch any exceptions like ValueError or ZeroDivisionError.


def convert(s):
    while True:
        try:     
            x, y = list(map(int, s.split("/")))
            if x >= 0 and y >= 0:
                if x <= y:
                    dec_res = x / y   
                    return round(dec_res * 100)               
        
        except (ValueError, ZeroDivisionError):
            pass    
    
def gauge(percentage):
    if percentage <= 1:
            return "E"            
    elif percentage >= 99:
            return "F"            
    else:
        return str(percentage)+"%" 
    
            
    
def main():   
    user_Input = input("Fraction: ")
    perc = convert(user_Input)
    print(gauge(perc))
        
        
        
        
                    
       




if __name__ == "__main__":    
    main()
    
    
    
    
    
#     while True:   
#         fraction_str = input("Fraction: ")
#         try:     
#            x, y = list(map(int, fraction_str.split("/")))
#            if x >= 0 and y >= 0:
#             if x <= y:
#                 dec_res = x / y   
#                 perc = round(dec_res * 100)
#                 if perc <= 1:
#                     print("E")
#                     break
#                 elif perc >= 99:
#                     print("F")
#                     break
#                 else:
#                     print (str(perc)+"%")  
#                     break
                    
#         except (ValueError, ZeroDivisionError):
#             pass




# if __name__ == "__main__":    
#     main()