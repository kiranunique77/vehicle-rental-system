class Vehicle:
    def __init__(self, vehicle_number, brand, rental_price):
        self.vehicle_number = vehicle_number
        self.brand = brand
        self.rental_price = rental_price

    def display_details(self):
        print("Vehicle Number:", self.vehicle_number)
        print("Brand:", self.brand)
        print("Rental Price:", self.rental_price)

    def calculate_rent(self, days):
        return self.rental_price * days


class Car(Vehicle):
    def __init__(self, vehicle_number, brand, rental_price, seats):
        super().__init__(vehicle_number, brand, rental_price)
        self.seats = seats

    def display_details(self):
        super().display_details()
        print("Number of Seats:", self.seats)

    def calculate_rent(self, days):
        return self.rental_price * days


class Bike(Vehicle):
    def __init__(self, vehicle_number, brand, rental_price, engine_capacity):
        super().__init__(vehicle_number, brand, rental_price)
        self.engine_capacity = engine_capacity

    def display_details(self):
        super().display_details()
        print("Engine Capacity:", self.engine_capacity, "cc")

    def calculate_rent(self, days):
        return self.rental_price * days


car = Car("CAR101", "Toyota", 2000, 5)

bike = Bike("BIKE101", "Honda", 800, 150)


print("CAR DETAILS")
car.display_details()
print("Rental for 3 days:", car.calculate_rent(3))
print()
print(" BIKE DETAILS ")
bike.display_details()
print("Rental for 3 days:", bike.calculate_rent(3))