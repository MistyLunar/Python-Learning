# 匿名函数
add1 = lambda x, y: x + y
add2 = lambda x: x + x
add3 = lambda: '我是add3函数'

result1 = add1(30, 10)
result2 = add2(30)
result3 = add3()
print(result1, result2, result3)

# 使用匿名函数实现计算效果
def calculate(func, a, b):
    print(f'计算结果为：{func(a, b)}')

calculate(lambda x, y: x + y, 30, 10)
calculate(lambda x, y: x - y, 30, 10)

# 注意点
# 1. 只能写一行，不能写多行代码
# 2. 不能写代码块（if、for、while）
# 3. 冒号右边必须是表达式，且只能写一个表达式
# 4. 表达式结果自动作为返回值

is_adult = lambda age: '成年' if age >= 18 else '未成年'
print(is_adult(18))
print(is_adult(13))