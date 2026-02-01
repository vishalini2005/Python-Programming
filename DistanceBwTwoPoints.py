import math
x1 = int(input('Enter x1 value:'))
y1 = int(input('Enter y1 value:'))
x2 = int(input('Enter x2 value:'))
y2 = int(input('Enter y2 value:'))
distance = math.sqrt(((x2-x1)**2)+((y2-y1)**2))
print('distance between two points =',distance)