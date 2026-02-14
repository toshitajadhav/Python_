queue=[]
while True:
    c=int(input('''
1=enqueue
2=dequeue
3=front
4=rear'''))
    if c==1:
        n=int(input("enter number="))
        queue.append(n)
        print(queue)
    elif c==2:
        del queue[0]
        print(queue)
    elif c==3:
        print(queue[0])
    elif c==4:
        print(queue[-1])
    elif c==5:
        break
    
