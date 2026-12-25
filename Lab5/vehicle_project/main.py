from models import Car, Truck, Motorcycle, ElectricCar, Vehicle
from garage import Garage


def demonstrate_methods_and_str():
    print("=== Задания 3–5: методы, property, __str__ ===")
    car = Car("Toyota", "Camry", 2020, 4)

    print("Начальная скорость:", car.speed)
    car.accelerate(60)
    print("После accelerate(60):", car.speed)
    car.brake(20)
    print("После brake(20):", car.speed)
    car.brake(100)
    print("После brake(100), не ниже нуля:", car.speed)
    car.stop()
    print("После stop():", car.speed)

    print("get_info():", car.get_info())
    print("print(car):", car)
    print(f"f-строка: В гараже {car}")

    try:
        car.speed = -10
    except ValueError as error:
        print("ValueError при отрицательной скорости:", error)

    print("Атрибут класса Vehicle.category:", Vehicle.category)
    print("Атрибут экземпляра car.brand:", car.brand)


def demonstrate_abc():
    print("\n=== Задание 8: абстрактный класс ===")
    try:
        Vehicle("Test", "Model", 2024)
    except TypeError as error:
        print("Нельзя создать экземпляр Vehicle:", error)


def demonstrate_polymorphism():
    print("\n=== Задание 9: полиморфизм ===")
    car = Car("Ford", "Focus", 2018, 5)
    truck = Truck("KamAZ", "5490", 2019, 18.0)
    moto = Motorcycle("Ural", "Gear Up", 2022, True)
    electric = ElectricCar("Tesla", "Model 3", 2023, 75.0, 500.0)

    car.speed = 100
    truck.speed = 50
    moto.speed = 80
    electric.speed = 120

    vehicles = [car, truck, moto, electric]
    for vehicle in vehicles:
        print(vehicle.get_info())
        print(vehicle.move(200))
        print("-" * 50)


def demonstrate_garage():
    print("\n=== Задания 10 и 12: Garage + новый класс ===")
    garage = Garage()

    car1 = Car("Toyota", "Camry", 2020, 4)
    car2 = Car("Ford", "Focus", 2018, 5)
    truck = Truck("KamAZ", "5490", 2019, 18.0)
    moto = Motorcycle("Ural", "Gear Up", 2022, True)
    tesla = ElectricCar("Tesla", "Model 3", 2023, 75.0, 500.0)

    for vehicle in (car1, car2, truck, moto, tesla):
        garage.add_vehicle(vehicle)

    print("Содержимое гаража:")
    garage.show_all()

    print("\nПоиск по марке 'Ford':")
    for vehicle in garage.find_by_brand("Ford"):
        print("Найдено:", vehicle.get_info())

    print("\nУдаляем Toyota Camry:")
    garage.remove_vehicle(car1)

    print("\nИтоговый гараж:")
    garage.show_all()


def main():
    demonstrate_methods_and_str()
    demonstrate_abc()
    demonstrate_polymorphism()
    demonstrate_garage()


if __name__ == "__main__":
    main()