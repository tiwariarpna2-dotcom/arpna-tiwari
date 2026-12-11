m = int(input("Enter the value of m: "))
n = int(input("Enter the value of n: "))

result = 1
for i in range(n):
    result = result * m

print(m, "raised to the power", n, "=", result)
