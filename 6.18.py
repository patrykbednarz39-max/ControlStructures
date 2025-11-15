x = int(input("x = "))
y = int(input("y = "))

if x == 0 and y == 0:
    print("Point is at the origin")
elif x == 0:
    print("Point lies on Y axis")
elif y == 0:
    print("Point lies on X axis")
elif x > 0 and y > 0:
    print("Point is in the first quadrant")
elif x < 0 and y > 0:
    print("Second quadrant")
elif x < 0 and y < 0:
    print("Third quadrant")
else:
    print("Fourth quadrant")
