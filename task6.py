class User:
    def __init__(self, name, id):
        self.name = name
        self.id = id


class Student(User):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)   # parent call
        self.dept = dept
        self.fees = fees


class Faculty(User):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = salary


class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id, salary)
        self.duration = duration



from abc import ABC, abstractmethod

class AbstractUser(ABC):

    @abstractmethod
    def get_details(self):
        pass


class User(AbstractUser):
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def get_details(self):
        return f"{self.name} {self.id}"
    



class Student:
    def __init__(self, name, fees):
        self.name = name
        self.fees = fees

students = [
    Student("Arun", 60000),
    Student("Bala", 45000)
]

students.sort(key=lambda x: x.fees)

for s in students:
    print(s.name, s.fees)




students = ["Arun", "Bala", "Charan"]

names = list(map(lambda x: x.upper(), students))

print(names)




fees = [60000, 45000, 70000]

high = list(filter(lambda x: x > 50000, fees))

print(high)




from functools import reduce

fees = [60000, 45000, 70000]

total = reduce(lambda acc, x: acc + x, fees, 0)

print(total)





def process_users(users, func):
    return list(map(func, users))


students = ["Arun", "Bala"]

result = process_users(students, lambda x: x.upper())

print(result)




from functools import reduce

class Student:
    def __init__(self, name, fees):
        self.name = name
        self.fees = fees

    def get_details(self):
        return f"{self.name} - {self.fees}"


students = [
    Student("Arun", 60000),
    Student("Bala", 45000),
    Student("Charan", 70000)
]

# Sort
students.sort(key=lambda x: x.fees)

# Filter
high = list(filter(lambda x: x.fees > 50000, students))

# Reduce
total = reduce(lambda acc, x: acc + x.fees, students, 0)

# Map
names = list(map(lambda x: x.name, students))


print("All Students:")
for s in students:
    print(s.get_details())

print("\nHigh Fee Students:")
for s in high:
    print(s.get_details())

print("\nTotal Fees:", total)

print("\nNames:", names)
