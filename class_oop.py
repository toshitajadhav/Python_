class Demo:
    a=10
obj=Demo()
print(obj.a)
print("**************************************************")
class Demo1:
    a=10
    def sum(self):
        print(20+30)
obj1=Demo1()
obj1.sum()
print("**************************************************")
class Demo2:
    def mul(self):
        print(9*9)
obj2=Demo2()
print(obj2.mul())
print("**************************************************")
class Student:
    def __init__(self,name,div):
        self.name=name
        self.div=div
    def display(self):
        print(self.name)
        print(self.div)
obj3=Student('Toshita','A')
class Demo:
    a=10
obj=Demo()
print(obj.a)
print("**************************************************")
class Demo1:
    a=10
    def sum(self):
        print(20+30)
obj1=Demo1()
obj1.sum()
print("**************************************************")
class Demo2:
    def mul(self):
        print(9*9)
obj2=Demo2()
print(obj2.mul())
print("**************************************************")
class Student:
    def __init__(self,name,div):
        self.name=name
        self.div=div
    def display(self):
        print(self.name)
        print(self.div)
obj3=Student('Toshita','A')
obj3.display()
print("**************************************************")
class BankAccount:
    def __init__(self,accountholder,balance):
        self.accountholder=accountholder
        self.balance=balance
    def deposit(self,amount):
        self.amount=amount
        print(self.accountholder)
        print(self.amount)
    def withdraw(self,amount):
        self.amount=amount
        print(self.accountholder)
        print(self.amount)
    def showbalance(self):
        print(self.balance)
obj4=BankAccount('Mitali',50000)
obj4.deposit(50000)
obj4.withdraw(2000)
obj4.showbalance()
print("**************************************************")
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        print("Area of rectangle=",self.length*self.breadth)
    def peri(self):
        self.p=2*self.length+self.breadth
        print("perimeter of rectangle",self.p)
obj5=Rectangle(20,10)
obj5.area()
obj5.peri()
print("**************************************************")
class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary
    def calbonus(self):
        if self.salary>=50000:
            print("Bonus:",self.salary*10/100)
        else:
            print("Bonus:",self.salary*5/100)
obj6=Employee(101,'Shashi',60000)
obj6.calbonus()
print("**************************************************")
class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price
    def show(self):
        print(self.title)
        print(self.author)
        print(self.price)
    def discount(self):
        self.dis=self.price*20/100
        self.final=self.price-self.dis
        print(self.title)
        print(self.author)
        print(self.price)
        print(self.final)
obj_book=Book('ikigai','kawaguchi',200)
obj_book.show()
obj_info=Book('mrityunjay','shivaji sawant',800)
obj_info.discount()