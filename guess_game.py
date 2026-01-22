import random
answer=random.randrange(1,101)
guess=None
i=0
while guess!=answer:
    i=i+1
    guess=int((input('请输入你的数字（1-100）：')))
    if(guess.isdigit()==False):
        print('请输入有效数字')
    elif guess<answer:
        print('太小了')
    elif guess>answer:
        print('太大了')
    elif guess==answer:
        print(f'恭喜你！你猜了{i:d}次就猜对了！')
        break