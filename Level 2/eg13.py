n = int(input())

for row in range(n):
    for col in range(row + 1):
        print(" ", end = " ")
    for i in range (0, row + 1, -1):
        print("#", end = " ")
    print()