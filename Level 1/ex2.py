n = int(input("Enter the year: "))
if n%100 == 0 and n%400 == 0:
    print("Leap year")
elif n%4 == 0 and n%100 != 0:
    print("Leap year")
elif n%100 != 0:
    print("Not a leap year")
#elif :
    #print("")
else:
    print("Not a leap year")
