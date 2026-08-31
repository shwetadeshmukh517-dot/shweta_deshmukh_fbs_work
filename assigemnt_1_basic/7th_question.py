#program to find the roots of quadatric equation
a=10
b=20
c=30

#-b(+,-)0.5*b**2-4*a*c/2*a
#x=b**2-4*a*c
#-b(+,-)0.5*x/2*a

x=b**2-4*a*c
root1 = -b+x*0.5/2*a
root2 = -b-x*0.5/2*a

print(root1)
print(root2)