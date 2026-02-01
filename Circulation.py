n=int(input("Enter the value for n:"))
L=[91,92,93,94,95]
print("Circulating the elements of list:")
for i in range(n+1):
    c=L[i:]+L[:i]
    print("Circulation ",i,'=',c)