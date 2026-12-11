try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    c = a / b
    print("Result =", c)

except ZeroDivisionError:
    print("Error: Cannot divide a number by zero.")
