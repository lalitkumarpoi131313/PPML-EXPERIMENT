import sys
a = 10
print("Size of Integer:", sys.getsizeof(a), "bytes")
b = 10.5
print("Size of Float:", sys.getsizeof(b), "bytes")
c = "Hello"
print("Size of String:", sys.getsizeof(c), "bytes")
d = [1, 2, 3, 4]
print("Size of List:", sys.getsizeof(d), "bytes")
e = (1, 2, 3, 4)
print("Size of Tuple:", sys.getsizeof(e), "bytees")
f = {"a": 1, "b": 2}
print("Size of Dictionary:", sys.getsizeof(f), "bytes")
