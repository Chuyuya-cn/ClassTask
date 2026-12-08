import random

correct=0
ans: int=0
wrong=[]
def task():
    a,b=random.randint(0,25),random.randint(0,25)
    global ans
    ans=a+b
    return input((f'{a}+{b}='))

for i in range(5):
    an = task()
    if not an.isdigit():
        print('输入的答案不合法，不得分.')
        wrong.append(i + 1)
    elif int(ans)==int(an) :
        correct+=1
    else:
        wrong.append(i + 1)
print(f'最终的得分为{20*correct}分')
print(f'错误的题号为{'、'.join(map(str,wrong))}')

