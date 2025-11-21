'''
inp=input().split(',')
l=[int(item) for item in inp]
new_l=[]
for i in l:
    if i not in new_l:
        new_l.append(i)
print(new_l)
'''
inp=input().split(',')
l=[int(a) for a in inp]
s=set(l)
newl=list(s)
print(newl)