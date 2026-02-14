dict={'name':'ram','age':22,'email':'ram123@gmail.com','contact':2345167896,'course':'python'}
print(dict['name'])
print(dict.get('contact'))
print("*******************************")
for i in dict:
    print(dict[i])
print("*******************************")
x=dict.keys()
for i in dict.keys():
    print(i)
print("********************************")
print(dict.values())
for i in dict.values():
    print(i)
print("************************************")
print(dict.items())
for a,b in dict.items():
    print(a,b)
print("*******************************")
del dict['email']
print(dict)
print(dict.pop('course'))
print("***********************************")
#d=dict(pet='cat',country='india')
#print(d)
print("*********************************")
nest={'course1':{'name':'python','fees':23000},
      'course2':{'name':'java','fees':22000}}
print(nest['course1']['name'])
print(nest['course2'])
print(nest)
print("++++++++++++++++++")
for c,d in nest.items():
    print(c,d)
