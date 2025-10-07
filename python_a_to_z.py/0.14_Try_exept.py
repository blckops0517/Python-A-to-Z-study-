# You can difine many exeption blocks

try:
  print(x)
except NameError:
  print("Variable x is not defined")
except:
  print("Something else went wrong")
finally:
  print("close")

# Use else key word to  no errors were raised
try:
  print("hi")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong")
