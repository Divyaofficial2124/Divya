a = int(input("Enter a: "))
n = a if a % 2 != 0 else a - 1

for i in range(n):
    print(2 * i + 1, end=", " if i < n - 1 else "")
