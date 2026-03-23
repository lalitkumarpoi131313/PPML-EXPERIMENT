
def reverse_string_recursive(s):

  if len(s) <= 1:
    return s
  else:
    return reverse_string_recursive(s[1:]) + s[0]
  print(reverse_string("hello"))

