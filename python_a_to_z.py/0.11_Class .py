# Class is a blueprint

class Vehicle:
    vehicle_type = "General Vehicle"
    
    # Properties

    def __init__(self, brand, model, year, top_speed):
        self.brand = brand      
        self.model = model      
        self.year = year       
        self.top_speed = top_speed  
    
    # Functions

    def describe_vehicle(self):
        return f"{self.year} {self.brand} {self.model}"
    
    def drive(self):
        return f"The {self.describe_vehicle()} is now driving at {self.top_speed} km/h."
    
    
    def set_top_speed(self, speed):
        self.top_speed = speed
        return f"Top speed for {self.describe_vehicle()} updated to {self.top_speed} km/h."


my_vehicle = Vehicle("Toyota", "Corolla", 2020, 180)    # Object 


print(my_vehicle.describe_vehicle())  
print(my_vehicle.drive())              

print(my_vehicle.set_top_speed(200))   

print("\n")
new=Vehicle("Tesla","T5",2018,"400KM/H",)

print(new.describe_vehicle())
print(new.set_top_speed("500KM/H"))

# Inheritence
print("\n")

class Airplane(Vehicle):
    def __init__(self, brand, model, year, top_speed):
        super().__init__(brand, model, year, top_speed)
    
    def describe_vehicle(self):
       return f"{self.year} {self.brand} {self.model}"
    
    def drive(self): 
       return f"The {self.describe_vehicle()} is now flying at {self.top_speed} km/h."
    
    

flight=Airplane("Boeing",741,1995,"988KM/h",)


print(flight.drive())
print(flight.set_top_speed(1000))

# Polymorphism
print("\n")

for v in (flight,my_vehicle):
   print(v.describe_vehicle())
   print(v.set_top_speed(1001))
