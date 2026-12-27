n = int(input())
if n<=1:
    print("Not a prime")
elif n == 2 or n == 3:
    print("Prime number")
else:
    for i in range(2, n):
        if n%i == 0:
            print("Divisor found")
            break
    else:
        print("Prime number")