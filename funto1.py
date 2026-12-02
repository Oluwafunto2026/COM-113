import math
a=float(input("Enter the a:"))
b=float(input("Enter the b:"))
c=float(input("Enter the c:"))

# discrimant
d=b**2-4*a*c

# Finnd the roots
if d>0:
    x1=(-b+math.sqrt(d))/(2*a)
    x2=(-b-math.sqrt(d))/(2*a)
    print("The Quardratic roots are:",x1,x2)
else:
    e=-b/ (2*a)
    g=1/ (2*a)* math.sqrt(-d)
    print("Two complex roots:")
    print(f"x1={e}+{g}i")
    print(f"x2={e}-{g}i")