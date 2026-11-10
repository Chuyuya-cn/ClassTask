
count=0
while True:
    n=int(input('请输入一个正整数n（输入0退出程序）'))
    if n==0:
        print(f'已退出程序，一共进行了{count}次计算')
        break
    elif n>=1:
        s=0
        for i in range(1,n+1):
            m=0
            for j in range(1,i+1):
                m+=j
            s+=(1/m)
        count+=1
        print(f'S的值为：{s:.3f}')
    else:continue