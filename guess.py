# 运行方法：python guess.py
# 玩法：输入 1-10 的数字，根据"大了/小了"提示猜中为止

import random

答案 = random.randint(1, 10)
print("我心里想了一个 1-10 之间的数字，猜猜看！")

while True:
    猜 = int(input("请输入一个数字："))
    if 猜 > 答案:
        print("大了")
    elif 猜 < 答案:
        print("小了")
    else:
        print("猜对了!")
        break
