# 60wap to entre a number to cheack wether it is a palindrom numaber or not
num = input("Enter a number: ")

if num == num[::-1]:
    print("It is a palindrome number")
else:
    print("It is not a palindrome number")
