h = int(input("Enter current hours: "))
m = int(input("Enter current minutes: "))
adm = int(input("Enter the minutes to add: "))

if 0>h or h>23 or m<0 or m>59 or adm<0:
    print("Enter valid input!")
else:
    tot = h*60 + m + adm
    d = tot//1440
    nh = tot//60
    if nh>23:
        nh = nh%24
    nm = tot%60
    print(f"{nh:02d}:{nm:02d} + {d} day(s)")
