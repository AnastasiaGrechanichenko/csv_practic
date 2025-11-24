from student_repository import *





if __name__ == '__main__':
    repository = Student_repository("users.csv")
    students = repository.get_all()
    for i in students:
        print(i)
    print(repository.get_by_id(4))

    user = {"id":5,"name": "Надежда", "age": 30}
    student = Student(5, "Глеб", 31)

    repository.add(student)


    # students = list()
    # with open(path,"r",encoding = "utf-8") as file:
    #     csv_text = file.readline()
    #
    #     for student in csv_text:
    #         st = csv_text.split(",")                            # это пока строка
    #         print(student, end = "")
    #         student1 = Student(st[0],int(st[1])) # записали имя и возраст
    #         print(student1.name,student1.age)
    #         students.append(student1)









