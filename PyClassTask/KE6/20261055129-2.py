def main(st):
    list=[]
    for i in (st):
        if 65<=ord(str(i))<=90:
           list.append(str(chr(ord(str(i))+32)))
        else:list.append(str(i))
    return ''.join(list)

while True:
    inp = input('请输入一个字符串，退出请输n或N')
    if inp == 'n' or inp == 'N':
        break
    else:
        print(main(inp))