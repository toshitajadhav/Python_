def list(name):
    print("hi",name)
list('tahira')
print("*****************************")
def func(a,b):
    print(a*b)
func(10,10)
print("*****************************")
def add(c,d):
    d=c+d
    return d
n1=22
n2=43
addition=add(n1,n2)
print(addition)
print("*****************************")
def sub(e,f):
    print(e-f)
n4=99
n5=44
sub(n4,n5)
print("*****************************")
#def info():
    #name=input("name:")
    #return name
#name1=info()
#print(name1)
print("*****************************")
def even(num):
    if num%2==0:
        print('even')
    else:
        print('false')
even(22)
print("*****************************")
def square(number):
    print(number*number)
square(9)
print("*****************************")
def min(x,y):
    if x>y:
        print("x is greater than y")
    else:
        ('x is smaller than y')
min(100,34)
print("*****************************")
def celsius():
    c=33
    f=(c*9/5)+32
    return f
fahrenheit=celsius()
print(fahrenheit)
print("*****************************")
def interest():
    p=9000
    r=10
    n=2
    i=p*r*n/100
    return i
si=interest()
print(si)
print("*****************************")
def table(inp):
    for i in range(1,10):
        print(i*inp)
table(4)
print("*****************************")
#prime number or not
def prime(num):
    if num<=0:
        False
    for i in range(2,num):
        if num%i==0:
            return False
    return True
p=prime(4)
print(p)
print("*****************************")
#Factorial of a number
def factorial(num4):
    fact=1
    for i in range(1,num4+1):
        fact*=i
    return fact
num4=3
f=factorial(num4)
print(f'Factorial of {num4} is {f}')
print("*****************************")
