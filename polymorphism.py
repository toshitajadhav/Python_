#Function overloading
class Tosh:
    def display(self,name=""):
        print("hello "+name)
obj=Tosh()
obj.display()
obj.display("Ishaan")
#Function overriding
class Sam:
    def samsung(self):
        print("welcome")
class Dam(Sam):
    def samsung(self):
        super().samsung()
        print('Dear')
obj3=Dam()
obj3.samsung()