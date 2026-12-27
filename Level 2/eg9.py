n = int(input())

n1, n2 = 0, 1

if n<=0:
    print("Enter a number greater than zero")
else: 
    while n>0:
        next_num = n1 + n2
        print(n1, end=" ")
        n1, n2 = n2, next_num
        n-=1