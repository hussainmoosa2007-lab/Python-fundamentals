n = abs(int(input()))
c = 0
s = 0
if n == 0:
    c = 1
    s = 0
else:
    while n>0:
        k = n%10
        s+=k
        n = n//10
        c+=1

print(f"Sum is: {s}, Digit(s) are: {c}")