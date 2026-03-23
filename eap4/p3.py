# List  in Celsius
celsius_list = [0, 25, 37, 100]


fahrenheit_list = []

# Convert  C to F
for c in celsius_list:
    f = (9/5) * c + 32
    fahrenheit_list.append(f)

#  result
print("Celsius temperatures:", celsius_list)
print("Fahrenheit temperatures:", fahrenheit_list)
