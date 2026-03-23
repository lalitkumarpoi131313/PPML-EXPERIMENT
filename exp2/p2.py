

print("Simple and Compound Interest Calculator")

principal = float(input("Enter Principal Amount (P): "))
rate = float(input("Enter Rate of Interest (R) per year: "))
time = float(input("Enter Time (T) in years: "))
simple_interest = (principal * rate * time) / 100


compound_amount = principal * (1 + rate/100) ** time
compound_interest = compound_amount - principal


print("\n----- Results -----")
print(f"Simple Interest: {simple_interest:.2f}")
print(f"Compound Interest: {compound_interest:.2f}")
print(f"Total Amount (Compound): {compound_amount:.2f}")
