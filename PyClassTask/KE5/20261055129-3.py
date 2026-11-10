count=0
success=False

database = [
    ['tom', 'jerry', 'user'],
    ['admin', 'dlut2023', 'admin'],
]


def login(username,password):
    global count,success
    for row in database:
        if username == row[0] and password == row[1]:
            if row[2]=="admin":
                print('登录成功，你的角色为系统管理员')
                success=True
                break
            elif row[2]=="user":
                print('登录成功，你的角色为普通用户')
                success=True
                break
            else:pass
    if not success:
        count+=1
        print(f'验证失败，还可以尝试{5-count}次！')



while True:
    if count>=5:
        print('尝试次数超过限制，请稍后再试！')
        break
    else:
        username,password=input('用户名 密码').split()
        login(username,password)
        if success:break
