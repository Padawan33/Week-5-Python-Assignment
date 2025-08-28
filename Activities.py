# --- Activity 1: Vehicle Class and Inheritance ---

class Vehicle:
    """
    A base class representing a generic vehicle.
    It has a constructor to initialize attributes and a method to describe it.
    """
    def __init__(self, make, model, year):
        # The constructor initializes the attributes of the object.
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False # A default attribute for the state of the vehicle.

    def start_engine(self):
        """A method to 'start' the vehicle's engine."""
        if not self.is_running:
            self.is_running = True
            print(f"The {self.make} {self.model}'s engine is now running.")
        else:
            print(f"The {self.make} {self.model}'s engine is already running.")

    def __str__(self):
        """
        A special method to return a string representation of the object.
        This is useful for printing the object directly.
        """
        return f"Vehicle: {self.year} {self.make} {self.model}"

# Now, let's create a subclass called Car that inherits from Vehicle.
# It inherits all attributes and methods from Vehicle.
class Car(Vehicle):
    """
    A class representing a specific type of Vehicle.
    It inherits from the Vehicle class and adds its own unique attributes.
    """
    def __init__(self, make, model, year, fuel_type):
        # Call the constructor of the parent class (Vehicle) to initialize
        # the inherited attributes.
        super().__init__(make, model, year)
        # Add a new attribute specific to the Car class.
        self.fuel_type = fuel_type

    def honk(self):
        """A method unique to the Car class."""
        print("Honk! Honk!")

# Create an object (an instance) of the Car class.
my_car = Car(make="Toyota", model="Camry", year=2020, fuel_type="Gasoline")

# Use the methods from both the parent and child classes.
print(my_car)
my_car.start_engine()
my_car.honk()


# --- Activity 2: Polymorphism Challenge! ---

# Let's create another class, Plane, that also has a 'move' method.
class Plane(Vehicle):
    """
    Another class representing a specific type of Vehicle, for the polymorphism example.
    """
    def __init__(self, make, model, year, wingspan):
        super().__init__(make, model, year)
        self.wingspan = wingspan

    def move(self):
        """
        A polymorphic 'move' method, specific to the Plane.
        This method overrides the parent's method (if it existed) or provides its own.
        """
        print(f"The {self.make} {self.model} is flying. ✈️")

# We can also add a 'move' method to our Car class for this challenge.
# We'll override the method we defined in the first activity.
class CarForPolymorphism(Vehicle):
    """A version of the Car class with a 'move' method for polymorphism."""
    def __init__(self, make, model, year, fuel_type):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type

    def move(self):
        """A polymorphic 'move' method, specific to the Car."""
        print(f"The {self.make} {self.model} is driving. 🚗")

# Create instances of our polymorphic classes.
my_car_poly = CarForPolymorphism(make="Honda", model="Civic", year=2022, fuel_type="Gasoline")
my_plane_poly = Plane(make="Boeing", model="747", year=1980, wingspan="64.4 meters")

# Now, let's create a list of these objects.
vehicles = [my_car_poly, my_plane_poly]

# We can iterate through the list and call the 'move' method on
# each object without needing to know its specific type.
# The correct 'move' method will be called automatically.
print("\n--- Demonstrating Polymorphism ---")
for vehicle in vehicles:
    vehicle.move()

