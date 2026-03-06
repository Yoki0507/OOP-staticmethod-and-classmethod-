# 1 topshiriq
class Odam:

    @staticmethod
    def kvadrat_yuzi(tomoni):
        return f"Kvadratning yuzi {tomoni*tomoni}"

print(Odam.kvadrat_yuzi(15))
# 2 topshiriq
class Counter:
    count=0

    @classmethod
    def counter(cls):
        cls.count=cls.count+1

obj1=Counter()
obj1.counter()
obj2=Counter()
obj2.counter()
obj3=Counter()
obj3.counter()
obj4=Counter()
obj4.counter()
obj5=Counter()
obj5.counter()
print(Counter.count)
# 3 topshiriq
class Student:

    @classmethod
    def change_school(cls,name):
        cls.school=name

    @staticmethod
    def qoshish(a,b):
        return a*b

Student.change_school("TATU")
print(Student.school)
print(Student.qoshish(5,3))
# 4 topshiriq
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    @classmethod
    def person(cls,obj):
        return f"Ismi {obj.name} Yoshi {obj.age}"

odam=Person("Qodirali",20)
print(Person.person(odam))
# 5 topshiriq
class Math:

    @staticmethod
    def qoshish(a,b):
        return a*b

print(Math.qoshish(6,7))