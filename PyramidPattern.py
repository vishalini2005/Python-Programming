# to print pyramid pattern1
n=int(input("Enter a value:"))
for i in range(1,n+1):
    for j in range(0,i):
        print("*",end=' ')
    print()
print('----------------------')

# to print pyramid pattern2
for i in range(1,n+1):
    print(' '*(n-i),end='')
    for j in range(1,i+1):
        print('*',end=' ')
    print()
print('----------------------')

# to print pyramid pattern 3
for i in range(1,n+1):
    for j in range(1,n-i+2):
        print('*',end=' ')
    print()
print('----------------------')

# to print pyramid pattern 4
for i in range(1,n+1):
    print(' '*(i-1),end=' ')
    for j in range(1,n-i+2):
        print('*',end=' ')
    print()