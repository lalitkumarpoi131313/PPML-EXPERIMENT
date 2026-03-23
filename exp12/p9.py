# wap to enter two number and swap using the bit wise oprator
a=int(input("enter a number of a:"))
b=int(input("enter a number of b:")) 
a=a^b
b=a^b
a=a^b
print("after convorstion the valu of a:",a)
print("after convorstion the valu of b:",b)
