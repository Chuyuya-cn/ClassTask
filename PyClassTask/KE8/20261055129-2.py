import random

sl=[['刘萌',0],
    ['王东',0],
    ['张涵',0],
    ['李欣',0]]


#1
for i in sl:
    i[1]= random.randint(50,101)

#2
sun=0
for i in sl:
    sun+=i[1]
print(f'{sun/(len(sl)):.2f}')

#3
lis=[]
for i in sl:
    if i[1]>(sun/(len(sl))):
        lis.append(i[0])
print(' '.join(map(str,lis)))

#4
sl.sort(key=lambda x:x[1])
print(sl)

