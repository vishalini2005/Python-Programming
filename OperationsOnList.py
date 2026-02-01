library = ['Books','Periodicals','Newspaper',
           'Manuscripts','Maps','Prints','Documents','Ebooks']
print('Library :', library)
print('First element :', library[0])
print('Fourth element :', library[3])
print('Items in library from index 0 to 4 :',library[0:5])
print('3rd or -7th element :', library[-7])
library2 = "Audio books"
library.append(library2)
print('Library list after append() :',library)
print('Index of \'Newspaper\' :', library.index('Newspaper'))
library.sort()
print('After sorting :', library)
print('Popped elements is :', library.pop())
print('After pop():', library)
library.remove('Maps')
print('After removing \'Maps\' :', library)
# inserting an element at specified index
# inserting 100 at 2nd index
library.insert(2, 'CDs')
print('After insertion :', library)
print('Number of Elements in library list :',library.count('Ebooks'))