# While loop we can execute a set of statements as long as a condition is true.

i = 1
while i < 100:
    print(i)
    i = i+10

# We can stop the loop even if the while condition is true, using break statment
print(" ")

x = 1 
while x < 20:
    print(x)
    x = x+2
    if x==10:
        break

# We can stop the current iteration, and continue with the next,Using a continue statement
print("")
 
n = 1 
while n < 10:
    n = n+1 
    if n == 5 :
        continue
    print(n)

# Using a else in while loop
print(" ")

z = 1
while z < 5:
    print(z)
    z = z+1
else:
    print("else worked in while")