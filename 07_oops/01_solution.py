class Car:
    total_Car = 0
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_Car += 1

    def get_brand(self):
        return self.__brand + " !"

    def set_model(self, model):
        self.__model = model + " @"

    def full_name(self):
        return f"{self.__brand} {self.__model}"

    def fuel_type(self):
        return "Digel our Pitrol"


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size


    def fuel_type(self):
        return "Electric charge"


# Electric Car
# my_tesla = ElectricCar("Tesla", "Model S", "85KWh")

# print(my_tesla.fuel_type)
# print(my_tesla.full_name())
# print(my_tesla.battery_size)

safari = Car("Tata",  "safari")
safariThree = Car("Tata",  "Nexon")
print(safari.fuel_type())
print(safari.total_Car)

# my_tesla.set_model("Model X")

# print(my_tesla.full_name())


# Normal Car
my_car = Car("Toyota", "Corolla")

# print(my_car.get_brand())
# print(my_car.full_name())

# my_car.set_model("Camry")

# print(my_car.full_name())


# # New Car
# my_new_car = Car("Tata", "Safari")

# print(my_new_car.get_brand())
# print(my_new_car.full_name())

# my_new_car.set_model("Nexon")

# print(my_new_car.full_name())