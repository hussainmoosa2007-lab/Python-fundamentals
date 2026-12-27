a,b,c = map(int, input().split())

if a+b<=c or a+c<=b or b+c<=a:
    print("Invalid outputs")
else:
    if a == b == c:
        print("Equilateral triangle")
    elif a == b or a == c or c == b:
        print("Isosceles traingle")
    else:
        print("Scalene Triangle")
