# computers tend to use ISO 8601, an international standard that prescribes that dates should be formatted
# in year-month-day (YYYY-MM-DD) order, no matter the country, formatting years with four digits, months with
# two digits, and days with two digits, “padding” each with leading zeroes as needed.

# In a file called outdated.py, implement a program that prompts the user for a date, anno Domini, in month-day-year
# order, formatted like 9/8/1636 or September 8, 1636, wherein the month in the latter might be any of the values in the list below:



months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


def main():
    while True:
       user_input = input("Date: ")
       count_commas = user_input.count(",")
       count_slash = user_input.count("/")
       try:

        if count_slash == 2:
            month, day, year = user_input.split("/")


        elif count_commas == 1:
                user_input = user_input.replace(",", "")
                month, day, year = user_input.split(" ")
                if month in months:
                    month = months.index(month) + 1
        else:
                break
        if int(month) in range(1, 12) and int(day) in range(1, 31):
            continue
       
        
       except ValueError:
           pass
    print(f"{int(year)}-{int(month):02}-{int(day):02}")  
    #       print("ERROR")
       
      
           
    #     date_list = user_input.split()






    #    if "/" in date:
    #     month, day, year = date.split("/")
    #     break
    #    elif "," in date:
    #     date = date.replace(",", "")
    #     month, day, year = date.split(" ")
    #     if month in months:
    #         month = months.index(month) + 1
    #         break
    #    if int(month) > 12 or int(day) > 31:
    #     continue    
    #    print(f"{year}-{int(month):02}{int(month):02}")







if __name__ == "__main__":
    main()
    #print(f"{n:02}")

# enter a string
# check if the string is January 1, 0001
