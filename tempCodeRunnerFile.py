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