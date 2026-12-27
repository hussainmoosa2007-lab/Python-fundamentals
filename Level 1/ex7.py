x, y = map(int, input().split(','))

if x == 0 and y == 0:
    print("Origin")
elif x ==0 and y !=0:
    print("Y-axis")
elif x!=0 and y == 0:
    print("X-axis")
elif x>0 and y>0:
    print("First quadrant")
elif x<0 and y<0:
    print("Third quadrant")
elif x>0 and y<0:
    print("Fourth quadrant")
elif x<0 and y>0:
    print("Second quadrant")
