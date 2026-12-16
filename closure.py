def outer():
    num = 10

    def inner():
        nonlocal num
        num += 1
        print(num)

    return inner

f = outer()
f()
f()
f()

# 结论：
# 1.outer函数中，被inner所使用到的那些变量，会被封存到【闭包单元(cell)】中
# 2.这些 cell 会组成一个 __closure__ 元组，最终放在了 inner 函数身上

# 打印 __closure__ 元组
print(f.__closure__)

# 打印 __closure__ 元组中的某一项
print(f.__closure__[0])

# 打印 __closure__ 元组中的某一项的具体值
print(f.__closure__[0].cell_contents)


f1 = outer()
f1()
f1()
f1()
print('*****************')
f2 = outer()
f2()