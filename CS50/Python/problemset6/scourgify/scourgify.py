# In a file called scourgify.py, implement a program that:

#     Expects the user to provide two command-line arguments:
#         the name of an existing CSV file to read as input, whose columns are assumed to be, 
#         in order, name and house, and
#         the name of a new CSV to write as output, whose columns should be, in order, first, last, and house.
#     Converts that input to that output, splitting each name into a first name and last name. 
#     Assume that each student will have both a first name and last name.

# If the user does not provide exactly two command-line arguments, or if the first cannot be read, 
# the program should exit via sys.exit with an error message.

import csv
import sys

def main(): 
    data_list = []    
    headers = ["firstname", "lastname", "house"]
    print(len(sys.argv))
    if len(sys.argv) == 1 or len(sys.argv) == 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) == 3:     
        if sys.argv[1].endswith(".csv") or sys.argv[2].endswith(".csv"):
            try:     
                with open(sys.argv[2], "w", newline="") as csvfile:
                    writer = csv.DictWriter(csvfile, fieldnames=headers )
                    writer.writeheader()
                    with open(sys.argv[1]) as csv_file:
                        csv_reader = csv.DictReader(csv_file)        
                        for row in csv_reader:
                            data_list.append(row)
                            
                        for item in data_list:
                            lname, fname = item["name"].split(", ")
                            house = item["house"]
                            
                            writer.writerow({headers[0]: fname, headers[1]: lname, headers[2]: house})
            except FileNotFoundError:
                sys.exit("File does not exist.") 
        else:
            sys.exit("Not a CSV File.")
    else:
        sys.exit("Too many command-line arguments.")  
       
 
if __name__ == "__main__":
    main()  