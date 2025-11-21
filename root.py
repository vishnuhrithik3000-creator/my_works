a=int(input("Enter coefficient a: "))
b=int(input("Enter coefficient b: "))
c=int(input("Enter coefficient c: "))


root1=0
root2=0
d=b**2-4*a*c
root1=(-b+d**0.5)/(2*a)
root2=(-b-d**0.5)/(2*a)
print("roots are:",root1,root2)