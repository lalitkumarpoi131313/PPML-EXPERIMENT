def simple_interest(principal, rate, time):
    """
    Calculate simple interest.
    
    SI = (Principal * Rate * Time) / 100
    """
    si = (principal * rate * time) / 100
    return si

# Example usage
print(simple_interest(1000, 5, 2))  # Output: 100.0
