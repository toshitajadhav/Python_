l=[1,2,3,4,5]
l.append(6)
print(l)
l.pop()
print(l)
print(l[-1])
print("********************************************")
l=[]
while True:
    c=int(input(''' 
       1=Push
       2=Pop
       3=Peek
       4=Display         
            '''))
    if c==1:
        n=int(input('enter the number:'))
        
        l.append(n)
        print(l)
    if c==2:
        if len(l)!=0:
            p=l.pop()
            print(p)
            print(l)
    if c==3:
        if l==0:
            print("empty stack")
        else:
            print(l[-1])
    if c==4:
        print(l)
    elif c==5:
        break
        