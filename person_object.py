class Person:
    max_age = 120
    planet = '地球'

    def __init__(self, name, age, gender):
        self.name = name
        self.gender = gender
        if age <= Person.max_age:
            self.age = age
        else:
            print(f'年龄超出范围，已经将年龄设置为最大值{Person.max_age}')
            self.age = Person.max_age

    def speak(self, msg):
        print(f'我叫{self.name}，年龄是{self.age}，性别是{self.gender}，我想说：{msg}')

p1 = Person('张三', 18, '男')
p2 = Person('李四', 22, '女')

print(p1)
print(p2)

print(p1.name)
print(p2.gender)

p1.address = '日本东京'
print(p1.__dict__)

print(type(p1))

p1.speak('豪到我了')

print(Person.__dict__)

print(Person.max_age)
print(p1.max_age)
print(p2.planet)

p3 = Person('王五', 150, '男')
print(p3.__dict__)