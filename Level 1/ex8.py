print("ax**2 + bx + c")
a, b, c = map(float, input().split())

if a == 0:
    print("Not a quadratic equation")
else:
     print(f"{a}x**2 + {b}x + {c}")
     
     d = b**2 - 4*a*c
     print(f"Discriminant: {d}")

     if d>0:
        print((-b-d**0.5)/(2*a), "and", ((-b+d**0.5)/(2*a)))
     elif d == 0:
        print("Repeated root:", (-b-d**0.5)/(2*a))
     elif d<0:
        print("No real roots")
