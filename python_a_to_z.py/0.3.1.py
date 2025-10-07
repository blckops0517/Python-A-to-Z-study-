# Loop in list

list = ["pen","pencil","scale","rubber"]
for x in list:
   print(x)

# Use the range() and len() functions to create a suitable iterable.
print(" ")

for i in range(len(list[1:3])):
    print(i)

# Using a While Loop
print(" ")

i = 0
while i<len(list):
    print(list[1:2])
    i = i+1

print("")
#using sort()
list = ["pen","pencil","scale","Rubber"]
list.sort()
print(list)    

print("")

list = ["pen","pencil","scale","Rubber"]
list.sort(reverse=True)
print(list)    

#You can also customize your own function by using the keyword argument key = function
def myfunc(n):
  return abs(n - 20)

list_1 = [100, 50, 65, 82, 23]

list_1.sort(key = myfunc)

print(list_1)



