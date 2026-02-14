import re
b="xyz@gmail.com"
match=re.search(r"\.",b)
print(match)
a=re.findall(r"[c]",b)
print(a)
c=re.search(r"^x",b)
print(c)
d=re.search(r"m$",b)
print(d)
e=re.findall(r"c.a",b)
print(e)
