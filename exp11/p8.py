# check palindrom using recarsive function
def reverse_number(n, rev=0):
    if n == 0:
        return rev
    return reverse_number(n // 10, rev * 10 + n % 10)

def is_palindrome(n):
    if n < 0:
        return False
    return n == reverse_number(n)

num = int(input("Enter a number: "))

if is_palindrome(num):
    print(num, "is a Palindrome number")
else:
    print(num, "is NOT a Palindrome number")
