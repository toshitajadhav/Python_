class Animal:
    def display(self,sound):
        self.sound=sound
        print(self.sound)
class Dog(Animal):
    def color(self):
        print("color is brown")
obj1=Dog()
obj1.display('bark')
obj1.color()
print("***************************")
#Multilevel
class Cat(Dog):
    def eats(self):
        print("drink milk")
obj2=Cat()
obj2.display('meow')
obj2.color()
obj2.eats()
print("***************************")
#Multiple Inheritance
class A:
    def a(self):
        print("hey")
class B:
    def b(self):
        print("toshita")
class C:
    def c(self):
        print("How are yoy?")
class E(A,B,C):
    def z(self):
        print("Hello,I am fine!")
obj7=E()
obj7.a()
obj7.b()
obj7.c()
obj7.z()


