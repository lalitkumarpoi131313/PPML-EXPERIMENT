
m = int(input("Enter starting number (m): "))
n = int(input("Enter ending number (n): "))

num_list = []

for i in range(m, n + 1):
    if i % 3 != 0:
        num_list.append(i)

print("\nList:", num_list)


total = sum(num_list)
average = total / len(num_list)
largest = max(num_list)
smallest = min(num_list)

print("Sum:", total)
print("Average:", average)
print("Largest:", largest)
print("Smallest:", smallest)
