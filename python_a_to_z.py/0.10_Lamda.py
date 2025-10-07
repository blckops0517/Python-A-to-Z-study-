

# Lamda function

# lambda argumentes: expressions

var = lambda a : a+25
print(var(5))

# Map() 

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(squared) 

# Filter() 

numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  