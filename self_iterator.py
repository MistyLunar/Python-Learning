# 需求：让for循环可以遍历Person的实例对象

# 实现方式1
# class Person:
#     def __init__(self, name, age, gender, address):
#         self.name = name
#         self.age = age
#         self.gender = gender
#         self.address = address
#
#     def __iter__(self):
#         return PersonIterator(self)
#
# class PersonIterator:
#     def __init__(self, p):
#         self.p = p
#         self.index = 0
#         self.attrs = [p.name, p.age, p.gender, p.address]
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.index >= len(self.attrs):
#             raise StopIteration
#         value = self.attrs[self.index]
#         self.index += 1
#         return value
#
# p1 = Person('张三', 18, '男', '北京昌平')
#
# for item in p1:
#     print(item)
#
# for item in p1:
#     print(item)



# 实现方式2
# class Person:
#     def __init__(self, name, age, gender, address):
#         self.name = name
#         self.age = age
#         self.gender = gender
#         self.address = address
#         self.__index = 0
#         self.__attrs = [name, age, gender, address]
#
#     def __iter__(self):
#         self.__index = 0
#         return self
#
#     def __next__(self):
#         if self.__index >= len(self.__attrs):
#             raise StopIteration
#         value = self.__attrs[self.__index]
#         self.__index += 1
#         return value
#
# p1 = Person('张三', 18, '男', '北京昌平')
#
# for item in p1:
#     print(item)
#
# for item in p1:
#     print(item)


# 进阶：迭代器玩的就是__next__
from cn2an import an2cn
class Person:
    def __init__(self, name, age, gender, address):
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address
        self.__index = 0
        self.__attrs = [name, age, gender, address]

    def __iter__(self):
        self.__index = 0
        return self

    def __next__(self):
        if self.__index >= len(self.__attrs):
            raise StopIteration
        value = self.__attrs[self.__index]
        # 将字符串转为大写
        if isinstance(value, str):
            value = value.upper()
        # 将数字转为汉语形式
        if isinstance(value, int):
            value = an2cn(value)
        self.__index += 1
        return value

p1 = Person('misty', 18, '男', '上海')

for item in p1:
    print(item)