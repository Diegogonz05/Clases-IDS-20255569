#3

X = int(input())
A = input()
B = input()

calculoA = int(len(A) / X)
calculoB = int(len(B) / X)


print(f"{A[0:calculoA]}{B[-calculoB:]}")

