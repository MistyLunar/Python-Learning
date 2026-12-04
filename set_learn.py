s1 = {10, 20, 30}
s1.add(50)
s1.update([78, 91])
s1.update((45, 55))
s1.update({23, 34})
print(s1)
s1.remove(20)
s1.discard(50) # 若元素不存在，不报错
s1.pop() # 随机移除一个元素，返回被移除的元素
s1.clear() # 清空集