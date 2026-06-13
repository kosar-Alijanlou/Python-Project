#transform persian calender to gregorian

entered_persian_year = int(input("please enter solar year : "))
entered_persian_month = int(input("please enter number of solar month : "))
entered_persian_day = int(input("please enter solar day : "))

def persianTOgregorian(year , month , day):
    if month<10:
        year +=621
    elif month==10 and day <= 10:
        year +=621
    else:
        year +=622
    print(f"your gregorian year is: {year}")

persianTOgregorian(entered_persian_year, entered_persian_month, entered_persian_day)
