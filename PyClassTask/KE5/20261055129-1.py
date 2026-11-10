d=int(input('请输入1-9的数字d：'))
n=int(input('请输入一个整数n：'))
s=0


def p(i):
    m=int(str(d)*i)
    print(m)
    return (m)


for i in range(1,n+1):
    s+=p(i)

print(f'所求和s={s}')