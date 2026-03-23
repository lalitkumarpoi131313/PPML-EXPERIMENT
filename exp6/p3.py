
n = int(input("Enter number of elements: "))
dict1 = {}

for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    dict1[key] = value

dict2 = {}
for key, value in dict1.items():
    dict2[value] = key
    
print("\nOriginal Dictionary:")
print(dict1)

print("\nReversed Dictionary:")
print(dict2)
