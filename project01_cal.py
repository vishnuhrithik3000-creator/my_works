a= int(input("enter number:"))
b=int(input("enter number:"))
operation = input("enter operation:")
if operation == "+":
    print(a+b)
elif operation == "-":
    print(a-b)
elif operation=="*":
    print(a*b)
elif operation=="/":
    print(a/b)
else:
    print("invalid operation")