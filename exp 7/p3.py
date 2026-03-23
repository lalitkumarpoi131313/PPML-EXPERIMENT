
paragraph = input("Enter a paragraph: ")

words = paragraph.split()

word_count = len(words)

palindrome_count = 0
for word in words:
    clean_word = word.lower()
    if clean_word == clean_word[::-1]:
        palindrome_count += 1

print("\nWords in reverse order:")
for word in words:
    print(word[::-1], end=" ")

print("\n\nTotal number of words:", word_count)
print("Number of palindrome words:", palindrome_count)
