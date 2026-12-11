import numpy as np

while True:
    print("\n----- NUMPY MENU -----")
    print("1. Create an array filled with 1's")
    print("2. Find maximum and minimum values")
    print("3. Dot product of two arrays")
    print("4. Reshape 1-D array to 2-D array")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter the size of array: "))
        arr = np.ones(n)
        print("Array filled with 1's:", arr)

    elif choice == 2:
        arr = np.array([10, 25, 5, 40, 15])
        print("Array:", arr)
        print("Maximum value:", np.max(arr))
        print("Minimum value:", np.min(arr))

    elif choice == 3:
        arr1 = np.array([1, 2, 3])
        arr2 = np.array([4, 5, 6])
        print("First Array:", arr1)
        print("Second Array:", arr2)
        print("Dot Product:", np.dot(arr1, arr2))

    elif choice == 4:
        arr = np.array([1, 2, 3, 4, 5, 6])
        print("Original 1-D Array:", arr)
        new_arr = arr.reshape(2, 3)
        print("Reshaped 2-D Array:")
        print(new_arr)

    elif choice == 5:
        print("Program terminated.")
        break
    else:
        print("Invalid choice! Please try again.")
