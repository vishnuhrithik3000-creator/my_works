p=input("enter a string:")
p=p.lower()
if p==p[::-1]:
    print("palindrome")
else:
    print("not palindrome")
