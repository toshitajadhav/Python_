class Student:
    def __init__(self):
        self.__name=""
    def getname(self):
        return self.__name
    def setname(self,name):
        self.__name=name
obj=Student()
obj.setname('Amruta')
print(obj.getname())
print("****************************************************************")
class School:
    def __init__(self):
        self.teacher=""
    def setname(self,teacher):
        self.teacher=teacher
    def getname(self):
        return self.teacher
obj1=School()
obj1.setname("Borkar M T")
print(obj1.getname())
print("****************************************************************")
class A:
    def __init__(self):
        self.city=""
    def setcity(self,city):
        self.city=city
    def getcity(self):
        return self.city
obj3=A()
obj3.setcity('Musoorie')
print(obj3.getcity())
print("***************************************************************")