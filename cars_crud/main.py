from Car_repository import *


if __name__ == '__main__':
    repository = Car_repository("cars.csv")
    car = Car(1,"Ferrari","K800")
    repository.add(car)
    car1 = Car(2,"BMW", "L345")
    repository.add(car1)
