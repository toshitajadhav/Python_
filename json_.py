import json
x={'a':'b','c':'d','e':'f'}
print(x)
print(type(x))
to_json=json.dumps(x)
print(to_json)
print(type(to_json))
y='{"name":"python","fees":"2000"}'
print(y)
print(type(y))
to_python=json.loads(y)
print(to_python)
print(type(to_python))
#reading and writing json file in python
file=open("posts.json","r")
x=file.read()
final=json.loads(x)
print(final["children"])
print("*******************************************")
file1=open("List.py","r")
u=file1.read()
final1=json.dumps(u)
print(final1)
print(type(u))