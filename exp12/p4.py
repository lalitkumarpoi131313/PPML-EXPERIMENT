# wap to enter a string and reverse and also print the vowle and consunat
s = input("Enter a string: ")

rev = s[::-1]
print("Reversed string:", rev)

vowels = "aeiouAEIOU"

print("Vowels:", end=" ")
for ch in s:
    if ch in vowels:
        print(ch, end=" ")

print("\nConsonants:", end=" ")
for ch in s:
    if ch.isalpha() and ch not in vowels:
        print(ch, end=" ")


