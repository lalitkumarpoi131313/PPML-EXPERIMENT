
fruits = ["apple", "banana", "mango", "orange", "grapes"]

print("Elements from 1st index to last index in reverse order:")
for fruit in fruits[:0:-1]:
    print(fruit)

print("\nLength of each element:")
for fruit in fruits:
    print(f"{fruit} -> {len(fruit)}")

reversed_fruits = []
for fruit in fruits:
    reversed_fruits.append(fruit[::-1])

print("\nList containing reverse of each element:")
print(reversed_fruits)
