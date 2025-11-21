def roots(a,b,c):
    root1=0
    root2=0
    d=b**2-4*a*c
    root1=(-b+d**0.5)/(2*a)
    root2=(-b-d**0.5)/(2*a)
    return root1, root2
a=int(input("Enter coefficient a: "))
b=int(input("Enter coefficient b: "))
c=int(input("Enter coefficient c: "))
root1, root2 = roots(a,b,c)
print("roots are:",root1,root2)