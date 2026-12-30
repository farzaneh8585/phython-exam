class Car:
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []

    def add_service(self, km):
        if len(self.service_history) == 0 or km > self.service_history[-1]:
            self.service_history.append(km)
            print(f"Service at {km} km added.")
        else:
            print(f"Error: {km} km is not greater than the last service ({self.service_history[-1]} km).")

    def needs_service(self):
        if len(self.service_history) == 0:
            return True
        return self.mileage - self.service_history[-1] > 10000

    def __str__(self):
        return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Mileage: {self.mileage} km"

    def __eq__(self, other):
        return self.brand == other.brand and self.model == other.model


def main():
    car1 = Car("Toyota", "Corolla", 2018, 85000)
    car2 = Car("Honda", "Civic", 2020, 42000)

    car1.add_service(50000)
    car1.add_service(70000)
    car1.add_service(60000)

    car2.add_service(25000)
    car2.add_service(38000)

    print(car1)
    print(car2)

    if car1 == car2:
        print("The two cars are equal.")
    else:
        print("The two cars are not equal.")

    print("Car 1 needs service:", car1.needs_service())
    print("Car 2 needs service:", car2.needs_service())


main()
