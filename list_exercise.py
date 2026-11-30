print("请输入成绩，输入‘q’结束")
score_list = []

while True:
    data = input('请输入成绩:')
    if data == 'q':
        break
    else:
        score_list.append(int(data))

if score_list:
    avg = sum(score_list) / len(score_list)
    pass_count = 0
    excellent_count = 0
    for item in score_list:
        if item >= 60:
            pass_count += 1
        if item >= 90:
            excellent_count += 1
    pass_rate = pass_count / len(score_list) * 100
    excellent_rate = excellent_count / len(score_list) * 100
    print('***********统计信息如下***********')
    print(f'总人数{len(score_list)}')
    print(f'最高分为{max(score_list)}')
    print(f'最低分为{min(score_list)}')
    print(f'合格人数{pass_count}')
    print(f'合格率{pass_rate:.1f}%')
    print(f'优秀人数{excellent_count}')
    print(f'优秀率{excellent_rate:.1f}%')
    print(f'平均分数{avg:.1f}')
else:
    print('您没有输入内容')
