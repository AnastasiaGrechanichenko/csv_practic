import csv

class Student:
    def __init__(self,id, name, age):
        self.id = id
        self.name = name
        self.age = age
        self.id = id


    def __str__(self):
        return f"{self.id}|{self.name}|{self.age}"

    def __dict__(self): # переопределение словаря
        return {"id":self.id,
               "name":self.name,
               "age": self.age
                }


class Student_repository:
    def __init__(self,path):
        self.__path = path

    @ property
    def path(self):
        return self.__path

    def get_all(self):# list of students from file
        students = list()
        with open(self.__path, "r", encoding="utf-8") as file:
            reader = csv.reader(file) # Для чтения из файла нам наоборот нужно создать объект reader:

            for row in reader:
                student1 = Student(int(row[0]), row[1], int(row[2]))
                students.append(student1)
        return students

    def get_by_id(self,id):
        with open(self.__path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)  # Для чтения из файла нам наоборот нужно создать объект reader(итератор)

            for row in reader:
                student1 = Student(int(row[0]), row[1], int(row[2]))
                if student1.id == id:
                    return student1
        return None

    def add(self,student): # принимает объект
        with open (self.__path,"a",newline="") as file:
            writer = csv.DictWriter(file,["id","name","age"])
            writer.writerow(student.__dict__())

    def update(self,student):
        students = self.get_all() # используем готовый метод
        for i in students:
            if i.id == student.id:
                i.name = student.name # нужно сделать сеттеры
                i.age = student.age
        self.write_all(students)

    def write_all(self,students):
        with open (self.__path,"w",newline="") as file:
            writer = csv.DictWriter(file,["id","name","age"])
            for i in students:
                writer.writerow()







