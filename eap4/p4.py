#  empty list
numbers = []

#  user input
n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)
numbers = list(set(numbers))

numbers.sort()

# Display 
print("Final list (duplicates removed and sorted):", numbers)
