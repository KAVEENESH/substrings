word = input("Enter a word: ")
print("Possible substrings are:")
for i in range(len(word)):
    for c in range(i + 1, len(word) + 1):
        print(word[i:c])