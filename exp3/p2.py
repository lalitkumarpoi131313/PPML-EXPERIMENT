import math
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the third number:"))
d=b*b-4*a*c
if d>0:
    r1=(-b+math.sqrt(d))/(2*a)
    r2=(-b-math.sqrt(d))/(2*a)
    print("two real rootes:",r1,r2)
elif d==0:
    r=-d/(2*a)
    print("real root",r)
else:
    print("no real root")
        