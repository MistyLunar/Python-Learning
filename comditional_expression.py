# 条件表达式的使用场景：简单的二选一场景
rain = True
eat = '外卖' if rain else '出去吃'

is_vip = False
disscount = 0.8 if is_vip else 1.0

is_login = False
msg = '欢迎回来！' if is_login else print('哈哈哈')

print(eat)
print(disscount)
print(msg)