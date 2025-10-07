import json

# some JSON:
x =  '{ "name":"John", "age":30, "city":"New York"}'

# parse x:
y = json.loads(x)

# the result is a Python dictionary:
print(y["age"],'\n')


# Convert into JSON using dumps()
# dict to json
d = {
  "name": "John",
  "age": 30,
  "city": "New York"
}


n = json.dumps(d)

print(n,"\n")

# List to json

li =['one','two','three'] 

c = json.dumps(li)

print(c,"\n")

# Indent parameter to define the numbers of indents

ind = {
    "name": "John",
    "age": 30,
    "city": "New York",
    "languages": ["English", "Spanish"]
}

# Convert Python object to JSON with indentation
json_data = json.dumps(ind,indent=5)

print(json_data,"\n")

json_data_sup = json.dumps(ind,indent=5,separators=(". ", " = "))

print(json_data_sup,"\n")

