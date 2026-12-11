try:
    n = int(input("Enter number of elements: "))
    numbers = []

    for i in range(n):
        num = int(input("Enter a number: "))

        if num in numbers:
            raise Exception("Duplicate number found!")

        numbers.append(num)

    print("List:", numbers)
    print("No duplicate numbers found.")

except Exception as e:
    print("Exception:", e)
