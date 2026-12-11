def check_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

num = int(input("Enter a number: "))
result = check_even(num)

if result == True:
    print(num, "is an Even number")
else:
    print(num, "is an Odd number")
