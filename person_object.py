class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

p1 = Person('张三', 18, '男')
p2 = Person('李四', 22, '女')

print(p1)
print(p2)

print(p1.name)
print(p2.gender)

p1.address = '日本东京'
print(p1.__dict__)

print(type(p1))