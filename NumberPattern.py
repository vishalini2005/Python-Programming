N=int(input("Enter a value for n:"))
for i in range(1,N+1):
    for k in range(N, i-1):
        print(" ", end=' ')
    for j in range(1, i+1):
        print(j, end=' ')
    for m in range(i-1, 0, -1):
        print(m, end=' ')
    print()