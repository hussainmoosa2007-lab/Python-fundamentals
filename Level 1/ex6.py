n = int(input("Enter your income: "))

if n<0:
    print("Invalid input")
else:
    if n<=300000:
        print("No income tax")
    elif n>300000 and n<=700000:
        print((n-300000)/20)
    elif n>700000 and n<=1000000:
        print(20000 + ((n-700000)/10))
    elif n>1000000:
        print(50000 + ((n-1000000)*0.15))
