import random
n=int(input('请输入随机数个数：'))
s=set()
lis=[]

for i in range(n):
    j=random.randint (1,n)
    s.add(j)
    lis.append(j)

all=set(range(1,n+1))
notin=all-s

print(f'生成的数列：\n'
      f'{' '.join(map(str,lis))}\n'
      f'其中不重复的数列：\n'
      f'{' '.join(map(str,s))}\n'
      f'没有随机出来的数列:\n'
      f'{' '.join(map(str,notin))}')
print(f'覆盖率为:{(100*len(s)/n):.1f}%\n'
      f'遗漏率为：{(100*(1-(len(s)/n))):.1f}%')
