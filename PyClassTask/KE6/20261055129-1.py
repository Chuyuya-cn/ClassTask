def isdigit(n):
    for i in str(n):
        if i not in '0123456789':
             return True
while True:
    inp=input('请输入一个字符串，退出请输n或N')
    if inp=='n'or inp=='N':
        break
    ret=isdigit(inp)
    if ret:
        print(f'{inp}字符串中不全是数字')
    else:
        print(f'{inp}字符串中全是数字')