eh, em = map(int, input().split(":"))
lh, lm = map(int, input().split(":"))
tem = (eh * 60) + em
tlm = (lh * 60) + lm

if eh > 23 or eh < 0 or lh > 23 or lh < 0 or em >59 or em < 0 or lm > 59 or lm < 0:
    print("Enter a valid time")
else:
    if tem < tlm:
        mins = tlm - tem
    elif tem > tlm:
        mins = (1440 - tem) + tlm
    elif tem == tlm:
        mins = 1440
    toth = mins//60
    totm = mins%60
    print(f"Total duration is {toth:02d}:{totm:02d}")
    if mins<= 30:
        tbh = 0
    elif mins>30:
        th = mins - 30
        tbh = th//60
        if th%60>0:
            tbh+=1
    if tbh == 0:
        fee = 0
    elif 1<=tbh<=2:
        fee = tbh*40
    elif 3<=tbh<=5:
        fee = 80 + (tbh - 2)*60
    elif tbh>5:
        fee = 260 + (tbh - 5)*100
        if fee>500:
            fee = 500
    print(f"Total fee:{fee}")
