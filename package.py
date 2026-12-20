# import 包名.模块名
# import trade.order
# import trade.pay
# import 包名.模块名 as 别名
# from 包名.模块名 import 具体内容1, 具体内容2, ......
# from 包名.模块名 import 具体内容1 as 别名1, 具体内容2 as 别名2, ......
# from 包名.模块名 import *
# from 包名 import 模块名
# from 包名 import 模块名 as 别名

# 关于 __init__.py 文件：
# 1.__init__.py 是包的初始化文件，在包被导入时，__init__.py 会被自动调用
# 2.__init__.py 中可以编写一些包的初始化逻辑
# 3.__init__.py 中所定义的内容，会被【from 包名 import *】形式全部引入
# 4.__init__.py 中也可以使用 __all__ 来控制包中的哪些模块可以被【from 包名 import *】引入


# from 包名 import *
# from trade import *
# print(a)
# print(b)
# print(order.max_order_amount)
# order.create_order()
# print(pay.timeout)
# pay.wechat_pay()

# import 包名
# import trade
# print(trade.a)
# print(trade.b)
# trade.order.create_order()
# trade.pay.wechat_pay()

# 测试一下引入子包
# from trade.hello.h1 import say_hello
# say_hello()

