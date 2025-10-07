#if else

a = 20
b = 20
if a < 30:
    print("first")
else:
    print("secound")

print("-------------------------------------------------------------------")


if b > a:
    print("if")
elif b < a:
    print("elif")
else:
    print("else")
    
# One line if statement


if a == b: print("is equal")

# One line if else statement


a = 2
b = 330
print("A") if a > b else print("B")

# Use and Operator, both condition are true


x = 100
y = 100
if x == y and x == y:
    print ("AND operator")

# If one condtion is true ,it works


j = 90 
k = 80 
if j == k or j > k:
    print("OR OPERATOR")

#


n = 10
m = 20
if not n == m :
    print("not operator")

# Nested if else


q = 40

if q > 10:
  print("Above ten,")
  if q > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")

# Pass statement to avoid getting an error.
print("-------------------------------------------------------------------")

p = 52
if p == 50:
   pass
else:
   print("pass statement")


