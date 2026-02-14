import os
f=open('lib.txt')
print(f.read())
print("********************************************")
with open('chp.txt',encoding='utf-8') as file:
    print(file.read())
print("********************************************")
with open('chp.txt',encoding='utf-8') as file1:
    print(file1.read(50))
print("********************************************")
with open('chp.txt') as file2:
    print(file2.readline())
    print(file2.readline())
    print(file2.readline())
print("********************************************")
with open('chp.txt',encoding='utf-8') as f3:
    for i in f3:
        print(i)
print("********************************************")
#file writing
with open('lib.txt','a') as f4:
    f4.write('The mountain is you')
with open('lib.txt') as f4:
    print(f4.read()) 
print("*********************************************")
with open('lib.txt','w') as f4:
    f4.write('The mountain is you')
with open('lib.txt') as f4:
    print(f4.read())
print("*********************************************")
with open('ass.txt','a') as f6:
    f6.write('Deep learning is hectic')
with open('ass.txt',encoding='utf-8') as f6:
    print(f6.read())
print("*********************************************")
#f9=open('tosh.txt','x')
#print(f9)
with open('tosh.txt','a') as f10:
    f10.write("I am a girl.")
with open('tosh.txt','r') as f10:
    print(f10.read())
print("*********************************************")
#delete files
os.remove('tosh.txt')
if os.path.exists('ass.txt'):
    os.remove('ass.txt')
else:
    print("file do not exist")   
print("*********************************************")
if os.path.exists('tosh.txt'):
    os.remove('tosh.txt')
else:
    print("file do not exist")  

