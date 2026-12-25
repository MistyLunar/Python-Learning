# 练习1：将一个二进制文件复制到指定位置
import os
# 源文件
source = '莫问归期.mp3'
# 目标地址
target = '/Users/misty/Music'

if not os.path.isdir(target):
    os.makedirs(target)

with open(source, 'rb') as f1, open(target + '/' + 'copy_musice.mp3', 'wb') as f2:
    while True:
        data = f1.read()
        if not data:
            break
        f2.write(data)

    print('复制完成')

# 练习2:
#   1.用户输入用户名和密码后，程序进行校验：
#   2.用户名不存在，提示“用户名未注册”，并记录日志
#   3.用户名存在，但密码错误，提示“密码错误”，并记录日志
#   4.用户名和密码均正确，提示“登录成功”，并记录日志

import time
users = {
    '张三': '123456',
    '李四': '888888',
    '王五': 'abc123'
}
username = input('请输入用户名')
password = input('请输入密码')

now = time.strftime('%Y-%m-%d %H:%M:%S')

if username not in users:
    print('该用户不存在')
    with open('log.txt', 'rt', encoding='utf-8') as file:
        file.write(f"{now}  {username} 登陆失败(用户未注册)\n")

elif users[password] != password:
    print('密码错误')
    with open('log.txt', 'rt', encoding='utf-8') as file:
        file.write(f"{now}  {username} 密码输入错误\n")
else:
    print('登陆成功')
    with open('log.txt', 'rt', encoding='utf-8') as file:
        file.write(f"{now}  {username} 登陆成功\n")







