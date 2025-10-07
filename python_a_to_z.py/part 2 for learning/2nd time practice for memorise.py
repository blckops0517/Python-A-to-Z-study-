# Secound time in first code for learning
print("-------------------------------------------------------------------")
print('this is a pycharm, community edition')
a = 1
b = 1.1
c = 1j+4
print(type(a))
print(type(b))
print(type(c))
print("------------------------------ string method -------------------------------------")
# Strings method

string="access a String using Index Value "
print(string[2])
print(string[2:])
print(string[2:5])
print(string[:5])
print(string[-4:])
print("--------------------------------------------------------------------")
print(string.upper())
print(string.lower())
print(string.strip())
print(string.title())                    # Capitalize the each word in given string
print(string.capitalize())               # Capitalize th first sentence of th given string
print("----------------------------- Function ---------------------------------------")

# Function

def hello(a,b):

    print('total:',a+b,'subtract:',a-b)

hello(2,5)
print("----------------------------- Function ---------------------------------------")
for x in range(-2,10):
    #if x == 4:
        #continue
    print(x)