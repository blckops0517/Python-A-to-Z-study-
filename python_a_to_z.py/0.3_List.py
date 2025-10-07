list = ["one","two",3,"four",True]
print(list)
print(type(list))

# Access list item using [] index position 

print(list[2])
print(list[1:3])                

if "one" in list:               #iruka <use in keyword>
    print("yes")               
if "one" not in list:           #ilaya <use not  in keyword>
    print("yes")
else:
    print("no")

# To change list items 

list[2]="6"
print(list)
list[1:3]="8","7"
print(list)

#Add items

list.insert(1,"super")
list.append("last")
list.extend("ext")

# Remove itemes

list.remove('one')
list.clear()
del list

