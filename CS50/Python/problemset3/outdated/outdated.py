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
        date = input("date: ")
        commas = date.count(",")
        slashes = date.count("/")

        if slashes == 2:
            month, day, year = date.split("/")
        elif commas == 1:
            month, day, year = date.split()

            if month in months:
                month = months.index(month) + 1
                day = day.replace(",", "")
        else:
            continue

        try:
            if 0 < int(month) > 12 or 0 < int(day) > 31:
                continue
            else:
                break
        except ValueError:
            continue

    print(f"{int(year)}-{int(month):02}-{int(day):02}")



if __name__ == "__main__":
    main()

