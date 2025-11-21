m=int(input("maths marks:"))
s= int(input("science marks:"))
e=int(input("english marks:"))
total=m+s+e
per=(total/3)
print("total marks=",total, "\n percentage=",per)
if per>=90:
    print("A")
elif per>=80:
    print("B")
elif per>=70:
    print("C")
else:
    print("Fail")