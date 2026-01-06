n = int(input("enter the number of rows: "))

for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == j or i + j == n + 1:
            print(" " + str(i), end="")
        else:
            print(" ", end="")
    print()
