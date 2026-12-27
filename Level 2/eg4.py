n = abs(int(input()))
odd = 0
even = 0
if n == 0:
    even = 1
while n>0:
    k = n%10
    if k%2 == 0:
        even+=1
    else:
        odd+=1
    n = n//10
print(f"{odd} odd, {even} even")