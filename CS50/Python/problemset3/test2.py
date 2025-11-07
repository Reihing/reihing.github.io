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
    month = 13
    day = 13
    if int(month) in range(1, 13) and int(day) in range(1, 32):
        print("good")
    else:
        print("bad")
    # while True:
    #     date = input("date: ")

    #     if "/" in date:
    #         month, day, year = date.split("/")
    #     elif "," in date:
    #         month, day, year = date.split()

    #         if month in months:
    #             month = months.index(month)
    #             month += 1
    #             day = day.strip(",")
    #     else:
    #         continue

    #     try:
    #         if int(day) > 31 or int(month) > 12:
    #             continue
    #         else:
    #             break
    #     except ValueError:
    #         continue
    # month = int(month)
    # day = int(day)
    # year = int(year)

    # print(f"{year}-{month:02}-{day:02}")




if __name__ == "__main__":
    main()