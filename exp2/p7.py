
int_val = int(input("Enter an integer: "))
string_val = input("Enter a string: ")
float_val = float(input("Enter a float: "))
bool_val = input("Enter True or False: ")
complex_val = complex(input("Enter a complex number (e.g., 3+4j): "))


bool_val = bool_val.lower() == "true"

print("\n-- Data Types --")
print("Integer:", type(int_val))
print("String:", type(string_val))
print("Float:", type(float_val))
print("Boolean:", type(bool_val))
print("Complex:", type(complex_val))