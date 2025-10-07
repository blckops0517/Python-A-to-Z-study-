
dict_= {"key":"value","key2":"value"}

# Dictionary items can be of any data type

This_dict= {"bike":"MT-15","color":True,"millege":45,"colours":["red","orange","blue"]}

print(This_dict)
print(type(This_dict))

print(This_dict["color"])           # Call a key name to get key value

print(len(This_dict))               # Dictionary length

# Using the dict() method to make a dictionary

new_dict=dict(name="raja",year=2002)
print(new_dict)

# Access a dictionary
print("")

new_dict.get("name")
print(new_dict)
x=new_dict.keys()
print(x)
y=new_dict.values()
print(y)

# Check if "raja" in the dictionary
print("")

if "raja " in new_dict:
    print("yes")
else:
    print("no")

# Update dictionary and This same method to add items in ditionary
print("")
#Update method & add method

new_dict.update({"last":"lll"})             # 1 method
new_dict["name"]="pooja"                    # 2 method

print(new_dict)

# Remove item

new_dict.popitem()      # To remove specific item
new_dict.pop()          # Remove last item
new_dict.clear()        # Clear the all items
del new_dict            # Delete the dictionary
