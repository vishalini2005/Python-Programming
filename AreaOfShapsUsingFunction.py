def square():
    side = int(input('Enter the side of a square:'))
    print('Area of a square:', side * side)

def rectangle():
    l = int(input('Enter the length of a rectangle:'))
    b = int(input('Enter the breadth of a rectangle:'))
    print('Area of a rectangle:', l * b)

def triangle():
    b = int(input('Enter the base of a triangle:'))
    h = int(input('Enter the height of a triangle:'))
    print('Area of a triangle:', 0.5 * b * h)

def circle():
    r = float(input('Enter the radius of a circle:'))
    print('Area of a circle:', 3.14 * r ** 2)

print('1.square\n2.Rectangle\n3.Triangle\n4.Circle')
n = int(input('Enter your choice:'))
if n == 1:
    square()
elif n == 2:
    rectangle()
elif n == 3:
    triangle()
elif n == 4:
    circle()
else:
    print('Invalid choice')