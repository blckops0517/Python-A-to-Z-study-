
# Differnt scopes

x = "global"

def outer_function():
    x = "enclosing"

    def inner_function():
        x = "local"
        
        print("Inner:", x)  # Refers to local x

    inner_function()
    print("Outer:", x)  # Refers to enclosing x

outer_function()
print("Global ", x)  # Refers to global x

# Using nonlocal for Enclosing Scope
print("")

def outer():
    x = "enclosing"
    
    def inner():
        nonlocal x
        x = "modified enclosing"
    
    inner()
    print(x)  # Prints: modified enclosing

outer()

# Modifying Global Variables in a Local Scope

x = "global"

def modify_global():
    global x
    x = "modified global"

modify_global()
print(x)  # Prints: modified global

