import random
import string
import os

# 随机生成 7 位字母数字组合
def random_str(length=7):
    # return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

    # 四舍五入保证长度奇数时分配合理
    num_digits = length // 2
    num_letters = length - num_digits

    digits = random.choices(string.digits, k=num_digits)
    letters = random.choices(string.ascii_letters, k=num_letters)

    # 合并后打乱顺序
    result = digits + letters
    random.shuffle(result)
    # 列表转string
    return ''.join(result)

    # 测试


# for _ in range(5):
#     s = random_str(7)
#     print(s, " 数字数量=", sum(c.isdigit() for c in s))
#




