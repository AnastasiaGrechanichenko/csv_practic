import csv

class Car:

    def __init__(self,id,model,registration_number):
        self.__id = id
        self.__model = model
        self.__registration_number = registration_number


    @ property
    def id(self):
        return self.__id

    @property
    def model(self):
        return self.__model

    @property
    def registration_number(self):
        return self.__registration_number

    @model.setter
    def model(self, value):
        self.__model = value

    @registration_number.setter
    def registration_number(self, value):
        self.__registration_number = value

    def __str__(self):
        return f"{self.__id}|{self.__model}|{self.__registration_number}"

    def __dict__(self):
        return {"id":self.__id,
                "model": self.__model,
                "registration_number": self.__registration_number
                }


class Car_repository:

    def __init__(self,path):
        self.__path = path

    @ property
    def path(self):
        return self.__path


    def get_all(self):
        cars = list()
        with open(self.__path,"r",encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                car1=Car(int(row[0]),row[1],row[2])
                cars.append(car1)
        return cars

    def get_by_id(self,id):
        with open(self.__path,"r",encoding = "utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                car1 =  Car(int(row[0]),row[1],row[2])
                if car1.id == id:
                    return car1
            return None

    def add(self,car):
        with open (self.__path,"a",newline = "") as file:
            writer = csv.DictWriter(file,["id","model","registration_number"])
            writer.writerow(car.__dict__())

    def update(self, car):
        cars = self.get_all()  # используем готовый метод
        for i in cars:
            if i.id == car.id:
                i.model = car.model  # нужно сделать сеттеры
                i.registration_number = car.registration_number
        self.write_all(cars)

    def write_all(self, cars):
        with open(self.__path, "w", newline="") as file:
            writer = csv.DictWriter(file, ["id", "model", "registration_number"])
            for i in cars:
                writer.writerow(i.__dict__())


    def del_by_id(self,id):
        cars = self.get_all()
        remaining_cars = []
        for car in cars:
            if car.id != id:
                remaining_cars.append(car)
        self.write_all(remaining_cars)




