n = int(input("Enter the number of units: "))

if n<0:
    print("Enter a positive integer")
elif n>=100:
    print("Total cost is:",(n-100)*5)
elif n>=200:
    print("Total cost is:",500+(n-100)*5)
else:
    print("Total cost is 0")
