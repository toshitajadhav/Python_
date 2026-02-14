str='Hello World'
print(str[2])
print(str[:11])
print(str[0:5])
print(str[0::2])
print(str[-1::-1])
#string iteration
s="I love my country"
len=len(s)
for i in range (len):
    print(s[i])
for i in range(len-1,-1,-1):
    print(s[i])
print(s[-1::-1])
#lower,upper,title,capitalize string
print(s.lower())
print(s.upper())
print(s.title())
print(s.capitalize())
#find,index,isdigit,isalpha,isalnum
print(s.find('o'))
i=s.index('c')
print(i)
a=s.isalpha()
print(a)
d='22'
print(d.isdigit())
alphanum='LONDON99'
print(alphanum.isalnum())
#chr()
x=chr(66)
print(type(x),x)
y=chr(89)
print(type(y),y)
z=chr(77)
print(z)
#ord()
char=ord('U')
print(type(char),char)
alpha=ord('z')
print(type(alpha),alpha)