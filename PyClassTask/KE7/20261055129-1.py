## 元组练习
from copy import deepcopy

print('**********元组练习**********')
t_tuple = ('Java语言','Python语言','C语言','大学计算机')
# 通过切片获得('Python语言',)
p1=t_tuple[0]


# 通过切片获得('Python语言', '大学计算机')
p2=t_tuple[1]
p2+=t_tuple[3]



# 更改第3个元素为'C++语言'，并输出元组t_tuple查看更改结果（作业中第1个元素指的是位置为0的元素，以下类推）
lis=list(t_tuple)
lis[2]='C++语言'
t_tuple=lis

print(t_tuple)

# 对t_tuple的中的课程按长度从大到小的排序，输出为列表
lis.sort()


## 列表练习1
print('\n**********列表练习1**********')
t_list = ["hello world",["辽宁","吉林","黑龙江"],'大连',[0,1,2,3,4,5,6,7,8,9],'大连']
# 请输出t_list的类型
print(type(t_list))

# 请输出t_list的长度
print(len(t_list))

# 请输出t_list的第2个元素
print(t_list[1])

# 请输出t_list的倒数第2个元素的后4个元素
print(t_list[-2][-4:])

# 请将t_list第1个元素修改为“Hello World”，并输出修改后的列表
t_list[0]='Hello World'
print(t_list)


## 列表练习2
print('\n**********列表练习2**********')
province_list = ['河北省', '山西省', '辽宁省', '吉林省', '黑龙江省', '江苏省', '浙江省', \
                 '安徽省', '福建省', '江西省', '山东省', '台湾省', '河南省', '湖北省', '湖南省',\
                 '广东省', '海南省', '四川省', '贵州省', '云南省', '陕西省', '甘肃省', '青海省']
# province_list 存储着所有省份的列表，请让用户输入一个名称，判断该省份是否在这个列表中
# 如果在，输出 xx省在该列表中，如果不在，输出 xx省不在该列表中
# 当用户如果输入的省份不带"省"字时，程序也应能判断
pl=str(input())[:2]
pl+='省'
if pl in province_list:
    print(f'{pl}在省份列表中')
else:
    print(f'{pl}不在省份列表中')





