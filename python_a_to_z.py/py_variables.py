#variablesname

NAME=10
name=20
__name__=50
name_yu=70
nAme_=22
name_Gu_Hu=54

#global variable

x = "awesome"

def myfunc():
    print("Python is " + x)

myfunc()

#access global scope

def myfuc1():
  global x1
  x1 = "nice"
myfuc1()
print("python is "+ x1)

