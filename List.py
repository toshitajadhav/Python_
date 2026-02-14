l=[2,3,4,5,6,7]
print("List of numbers:",l)
#slicing
print(l[0::2])
print(l[0:3])
print(l[0:])
print(l[:5:3])
print(l[0:-2])
print(l[-1::-1])
#list iteration
l1=['a','b','c',[6,4,8]]
n1=len(l1)
for i in range(n1):
    print(l1[i])
for i in l1:
    print(i)
#reverse list
lis=[1,2,3,4,5,6]
n=len(lis)
for i in range(n-1,-1,1):
    print(lis[n])
#list methods
del lis[1]
print(lis)
print(lis.pop(0))
print(lis)
print(lis.remove(6))
print(lis)
l.clear()
print(l)
lis[0]=100
print(lis)
lis.insert(3,200)
print(lis)
li=[0,0,0]
print(lis.append(li))
print(lis)
print(lis.append(99))
print(lis)
li1=[0,0,0]
print(lis.extend(li1))
print(lis)
t=(22,33,44)
print(lis.extend(t))
print(lis)
#list comprehension
l4=[]
for i in range(1,101):
    l4.append(i)
print(l4)
tosh=[]
for i in range(1,51,2):
    tosh.append(i)
print(tosh)
no=[m for m in range(21,51)]
print(no)
num=[n for n in range(0,2)]
print(num)
s="hello"
d=[a for a in s]
print(d)
p="i love my country"
c=[i for i in p]
print(c)
print(len(c))
print(len(p))
#count(),min(),max(),reverse(),sort(),index()
count=[11,22,33,44,55,66,77,33,55,55,55]
print("count how much times the 55 has occurred in the list=",count.count(55))
max=max(count)
print("maximum number in the list=",max)
min=min(count)
print("minimum number in the list=",min)
print(count.reverse())
print("reversed list=",count)
print(count.sort())
print("sorted list=",count)
print(count.index(44))
#ZIP function
id=[1,2,3,4]
for a,b in zip(id,l1):
    print(a,b)
#convert string to list
n='Jolly loves jelly'
l5=n.split()
print(l5)
l6=[]
for i in range(1,4):
    n2=input('Enter the number:'+str(i))
    print(n2)
    l6.append(n2)
print(l6)
