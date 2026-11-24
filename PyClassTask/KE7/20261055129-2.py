st=str(input('请随机输入一串字符串'))
se=set()
lis=[]
for i in range(len(st)):
    if st[i] not in se:
        lis.append(str(st[i]))
    se.add(st[i])
print(f'按字符在原字符串中出现的顺序为：{''.join(lis)}')
so=reversed(sorted(list(lis)))
print(f'按字符的编码从大到小的顺序为：{''.join(so)}')
