n = int(input())
temp = n
count = 0
Sum = 0
original = n

if n < 0:
    print("Armstrong is always positive")
else:
    while n > 0:
        count += 1
        n = n // 10
    while temp > 0:
        digit = temp % 10
        arm = digit ** count
        Sum += arm
        temp = temp // 10
    if original == Sum:
        print("Armstrong number")
    else:
        print("Not an Armstrong number")