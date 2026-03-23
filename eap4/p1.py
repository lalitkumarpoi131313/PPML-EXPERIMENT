# Generate Fibonacci series up to 100
fib = [0, 1]

while True:
    next_term = fib[-1] + fib[-2]
    if next_term > 100:
        break
    fib.append(next_term)


even_terms = [num for num in fib if num % 2 == 0]

even_sum = sum(even_terms)

print("Fibonacci series up to 100:", fib)
print("Even-valued terms:", even_terms)
print("Sum of even-valued terms:", even_sum)
