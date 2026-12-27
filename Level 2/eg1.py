n = int(input())
total = 0 
i = 1
while i<=n:
    print(i)
    i+=1

for k in range(n+1):
    total += k
print(f"Total: {total}")