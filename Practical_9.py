t1 = (1, 2, 5, 7, 9, 2, 4, 6, 8, 10)

# a) Print tuple in two separate lines
print("a) Tuple in two separate lines:")
mid = len(t1) // 2
print(t1[:mid])
print(t1[mid:])

# b) Store even values in another tuple
t2 = tuple(x for x in t1 if x % 2 == 0)
print("\nb) Even values in t2:", t2)

# c) Concatenate another tuple with t2
t3 = (11, 13, 15)
t4 = t2 + t3
print("\nc) Concatenated tuple:", t4)

# d) Find maximum and minimum values
print("\nd) Maximum value:", max(t1))
print("Minimum value:", min(t1))
