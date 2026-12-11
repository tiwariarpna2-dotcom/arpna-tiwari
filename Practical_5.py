str1 = input("Enter a string: ")

while True:
    print("\n----- STRING OPERATIONS -----")
    print("1. Find frequency of a character")
    print("2. Replace a character")
    print("3. Remove first occurrence of a character")
    print("4. Remove all occurrences of a character")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        ch = input("Enter character to find: ")
        print("Frequency:", str1.count(ch))

    elif choice == 2:
        old = input("Enter character to replace: ")
        new = input("Enter new character: ")
        str1 = str1.replace(old, new, 1)
        print("Updated string:", str1)

    elif choice == 3:
        ch = input("Enter character to remove: ")
        str1 = str1.replace(ch, "", 1)
        print("Updated string:", str1)

    elif choice == 4:
        ch = input("Enter character to remove: ")
        str1 = str1.replace(ch, "")
        print("Updated string:", str1)

    elif choice == 5:
        print("Exiting the program...")
        break

    else:
        print("Invalid choice! Please try again.")
