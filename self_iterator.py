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


# 1.迭代器是惰性计算，不会一次性生成所有结果，所以能显著降低内存占用
# 2.当数据量很大，不确定要用多少结果时，推荐使用迭代器

import tracemalloc

# 使用迭代器实现
class Fibo:
    def __init__(self, total):
        self.total = total
        self.index = 0
        self.pre = 1
        self.cur = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= self.total:
            raise StopIteration
        if self.index < 2:
            value = 1
        else:
            value = self.pre + self.cur
            self.pre = self.cur
            self.cur = value
        self.index += 1
        return value

# 不用迭代器实现
def fibo(total):
    if total <= 0:
        return []
    if total == 1:
        return [1]
    nums = [1, 1]
    for i in range(2, total):
        nums.append(nums[-1] + nums[-2])
    return  nums

# 看内存占用
# tracemalloc.start()
# f1 = Fibo(0)
# m = tracemalloc.get_traced_memory()[1]
# print(f'内存占用是：{m / 1024 / 1024}MB')

# tracemalloc.start()
# f1 = fibo(100000)
# m = tracemalloc.get_traced_memory()[1]
# print(f'内存占用是：{m / 1024 / 1024}MB')

# f1 = Fibo(100000)
# for n in f1:
#     if n > 100:
#         break
#     print(n)
