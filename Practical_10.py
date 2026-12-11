def copy_odd_lines():
    with open("file1.txt", "r") as f1:
        lines = f1.readlines()

    with open("file2.txt", "w") as f2:
        for i in range(len(lines)):
            if i % 2 == 0:
                f2.write(lines[i])

    print("Odd numbered lines copied successfully.")

copy_odd_lines()
