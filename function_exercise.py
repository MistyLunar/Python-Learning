def calc_total(*nums):
    """
    计算总运动量
    :param nums:每一天的运动量
    :return:总运动量
    """
    return sum(nums)

def calc_avg(total, days=7):
    """
    计算平均值
    :param total:总运动量
    :param days:天数
    :return:平均值
    """
    return total / days

def check_success(total, goal=120):
    """
    判断本次挑战是否成功
    :param total:总运动量
    :param goal:目标数量
    :return:成功或失败的具体信息
    """
    if total >= goal:
        return '恭喜，挑战成功'
    else:
        return '抱歉，挑战失败'

def main(title, duration):
    print(f"{title}{duration}天健身挑战赛(请输入每天的数量)")

    nums = []

    for i in range(duration):
        num = int(input(f"第{i + 1}天运动量："))
        nums.append(num)

    total = calc_total(*nums)
    avg = calc_avg(total, duration)
    result = check_success(total)

    print(f"总运动量：{total}")
    print(f"平均每天运动量：{avg:.1f}")
    print(result)

main("引体向上", 7)
