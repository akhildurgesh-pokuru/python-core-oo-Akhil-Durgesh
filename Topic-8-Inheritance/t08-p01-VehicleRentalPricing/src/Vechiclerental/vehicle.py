
class Vehicle:
    def __init__(self, name, daily_rate):
        self.name = name
        self.daily_rate = daily_rate

    def rent_cost(self, days):
        return self.daily_rate * days


class Car(Vehicle):
    def __init__(self, name):
        super().__init__(name, 2000)

    def rent_cost(self, days):
        return super().rent_cost(days) + (300 * days)


class Bike(Vehicle):
    def __init__(self, name):
        super().__init__(name, 500)


# Main Program
car = Car('Swift')
bike = Bike('Splendor')

print(car.rent_cost(3))
print(bike.rent_cost(3))
