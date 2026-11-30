class Descriptor_1:
    min_salary = 1000

    def __init__(self):
        self.value = None

    def __get__(self, instance, owner):
        return self.value

    def __set__(self, instance, value):
        if value < self.min_salary:
            raise ValueError("Salary cannot be negative")
        self.value = value


class Descriptor_2:

    def __init__(self):
        self.value = None

    def __get__(self, instance, owner):
        return self.value

    def __set__(self, instance, value):
        print("Setting age to", value)
        if value < 18:
            raise ValueError("Age cannot be less than 18")
        self.value = value


class Worker:
    salary = Descriptor_1()
    age = Descriptor_2()

    def __init__(self, name, surname, position):
        self.name = name
        self.surname = surname
        self.position = position


worker_1 = Worker("John", "Doe", "Engineer")
worker_1.salary = 1000
worker_1.age = 170
print(worker_1.salary)
print(worker_1.age)
