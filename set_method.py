s1 = {10, 20, 30, 40, 50}
s2 = {30, 40, 50, 60, 70}
result = s1.difference(s2)
print(result)
s1.difference_update(s2)
print(s1)
s3 = s1.union(s2)
print(s3)

result = s1.issubset(s2)
print(result)

result = s1.issuperset(s2)
print(result)

result = s1.isdisjoint(s2)
print(result)


