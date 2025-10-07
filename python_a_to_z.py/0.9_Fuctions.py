# def keyword to create  fuction

def add_numbers(a,b):
    return (a+b)



x = add_numbers(5,5)
print(x)

# Function with default arguments:
print("")

def def_arg(name,school="you not mention the school "):
    print(f"This is your name of {name} and {school}")


print(def_arg("keerthi",))

# Function that returns multiple values:
print("")

def mult_ret():
    name = "pooja"
    state = "TN"
    std = "12th"
    return(name,state,std)

x,y,z = mult_ret()
print(f"i'am {x} coming from {y}  i'am studied {z} standard")

# Recursion fuction
print("")
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(4))

# Function with variable-length arguments 

def print_numbers(*args):
    for number in args:
        print(number)

print(print_numbers(1,2,3,59))