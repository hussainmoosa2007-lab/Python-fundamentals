date, month, year = map(int, input().split())
#md = 0

if date > 31 or date < 1 or month < 1 or month > 12 or year < 1:
    print("Invalid date")
else:
    if month == 2:
        if (year%4 == 0 and year % 100 != 0) or year%400 == 0:
            md = 29
        else:
            md = 28
    elif month == 4 or month == 6 or month == 9 or month ==11:
        md = 30
    else:
        md = 31

    if date > md:
        print("Enter valid date")
    elif date == md and month<12:
        date = 1
        month += 1
        print(f"{date}/{month}/{year}")
    elif date == md and month == 12:
        date, month = 1, 1
        year+=1
        print(f"{date}/{month}/{year}")
    elif date<md:
        date+=1
        print(f"{date}/{month}/{year}")
