# Tuples 

tuple_one=("one string",)                  #This is also a tuples ,(comma) is  important, if put a single string in tuples.

tuple_1=("name","class","school")

print(len(tuple_1))                         #Return a number of items
print(type(tuple_one))

# Access a item in tuples same as list
print("")

print(tuple_1[2])
print(tuple_1[:])
print(tuple_1[:3])
print(tuple_1[1:])
print(tuple_1[1:3])

# Update a item in tuple. Already we know tuple is unchangable. So change tuples to list 
print("")

my=list(tuple_one)                          #1 method
my[0]="add"                                 #2 method
my.append("last")                           #3 method
tuple_one=tuple(my)
print(tuple_one)

# Unpack tuples
print(" ")

x,y,z=tuple_1
print(x)
print(y)
print(z)

# Loop Through a Tuple. Same as list 
print(" ")

for x in tuple_1:
    print(x)

for i in range(len(tuple_1)):               #Create a suitable iterable.
    print(i)

print("")

n=0
while n < len(tuple_1):                     #Through all the index numbers.
    print(tuple_1[2])
    n=n+1

# Join a tuples
print("")

new_tuple=tuple_1+tuple_one                 #Using a + operator to join
print(new_tuple)

# Multiply the content of a tuple a given number of time using a * operator
print("")

mul_tuple=tuple_1*2
print(mul_tuple)

# If you want to delete a tuple 

del tuple_one
