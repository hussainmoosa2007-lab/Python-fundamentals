c1 = int(input("Enter the column: "))
r1 = int(input("Enter the row: "))

if r1>8 or r1<1 or c1>8 or c1<1:
    print("Out of the board!")
else:
    c2 = int(input("Enter the column to move: "))
    r2 = int(input("Enter the row to move: "))
    dr = abs(r1 - r2)
    dc = abs(c1 - c2)
    if c2<1 or c2>8 or r2<1 or r2>8:
        print("Invalid coordinate")  
    elif (dr == 1 and dc == 2) or (dc == 1 and dr == 2):
        print(f"({dr},{dc})")
        print("Valid knight move")
    else:
        print("Invalid knight move")    
