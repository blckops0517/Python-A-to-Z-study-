
# Copy method for list
list_1 =["car","bike","flight","train"]

new_list1 =list.copy()
my=list(new_list1)
my1=list_1[:]

# Join two list 

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2           #1 method

for x in list2:                 #2 method
  list1.append(x)

list1.extend(list2)             #3 method
print(list1)


