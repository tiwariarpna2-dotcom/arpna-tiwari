str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

indices = []
start = 0

while True:
    index = str1.find(str2, start)
    if index == -1:
        break
    indices.append(index)
    start = index + 1

if len(indices) == 0:
    print(-1)
else:
    print("Indices of all occurrences:", indices)
