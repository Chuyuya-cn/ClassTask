
# （1）创建两个社团字典
xq_dict = {
    2021005: ['关琪', 19],
    2021025: ['吴岩', 21],
    2021018: ['陈墨', 19],
    2021047: ['张东', 22]
}

wq_dict = {
    2021003: ['赵振', 19],
    2021025: ['吴岩', 21],
    2021029: ['王恒', 19],
    2021088: ['李冬', 21]
}

# （2）补录象棋社团成员，修改围棋社团成员年龄
xq_dict[2021069] = ['刘星', 20]
wq_dict[2021029][1] = 20

# （3）合并两个社团字典
ql_dict = {}
ql_dict.update(xq_dict)
ql_dict.update(wq_dict)

# （4）输出合并后的社团成员信息
print('棋类社团成员有：')
for key, value in ql_dict.items():
    print(key, value[0], value[1])

# （5）定义函数查询年龄
def query_age(x):
    if x in ql_dict:
        print(f'{x}学号的年龄为{ql_dict[x][1]}')
    else:
        print(f'输入学号{x}不存在！')

# 循环查询
while True:
    a = input('请输入学号（输入n/N退出）：').strip()

    if a == 'n' or a == 'N':
        break
    elif a.isdigit():
        query_age(int(a))
    else:
        print(f'输入学号{a}不存在！')
