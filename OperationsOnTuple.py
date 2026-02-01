# python code for various tuple operation
# declaring a tuple of components of a car
car = ('Engine','Battery','Alternator','Radiator','Steering','Break','SeatBelt')
# Print the complete tuple
print('Components of a car :', car)
# printing first element
print('First element :', car[0])
# printing fourth element
print('Fourth element :', car[3])
# printing tuple elements from 0th index to 4th index
print('Components of a car from 0 to 4 index :',car[0:5])
# printing tuple -7th or 3rd element from the list
print('3rd or -7th element :', car[-7])
# finding index of a specified element
print('Index of \'Alternator\' :', car.index('Alternator'))
# number of elements in car tuple
print('Number of Elements in car tuple :',car.count('SeatBelt'))
# length of car tuple
print('Length of Elements in car tuple :', len(car))