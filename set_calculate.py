s1 = {1, 2, 3, 4, 5, 6}
s2 = {4, 5, 6, 7, 8, 9}
result = s1 | s2 #并集
print(result)

result = s1 & s2 #交集
print(result)

result = s1 - s2 #差集
print(result)

result = s1 ^ s2 #对称差集
print(result)