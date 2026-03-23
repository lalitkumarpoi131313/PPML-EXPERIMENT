# Input a sentence
sentence = input("Enter a sentence: ")

# Store each word into a list
word_list = sentence.split()

# Display elements with their index using enumerate()
print("\nWords with index:")
for index, word in enumerate(word_list):
    print(index, word)

# Create another list having a series of numbers
number_list = list(range(1, len(word_list) + 1))

# Combine both lists using zip() to create a third list
combined_list = list(zip(word_list, number_list))

# Display the third list
print("\nCombined list using zip():")
print(combined_list)
