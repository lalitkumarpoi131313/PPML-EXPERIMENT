# find a power of a number using recarstion
def power(base, exponent):
    
    if exponent == 0:
        return 1
    
    
    return base * power(base, exponent - 1)

result = power(2, 5)
print("Result:", result)