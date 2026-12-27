n = int(input())
fact = 1
if n < 0:
    print("Not defined")
elif n == 0 or n == 1:
        print("1")
else: 
    for i in range(n, 1, -1):
        fact*=i
    print(fact)