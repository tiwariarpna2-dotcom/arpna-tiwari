def letter_frequency():
    sentence = input("Enter a sentence: ")
    frequency = {}

    for ch in sentence:
        if ch.isalpha():
            if ch in frequency:
                frequency[ch] += 1
            else:
                frequency[ch] = 1

    print("Frequency of each letter:")
    for letter, count in frequency.items():
        print(letter, ":", count)

letter_frequency()
