n = int(input())
k = 0
l = 1
for i in range(1, 11):
    print(f"{n} x {i} = {i*n}")

print("")

for h in range(0, n+1):
    if h%2 == 0:
        k += h
print(k)

print()

for j in range(1, n+1):
    l *= j
print(l)
