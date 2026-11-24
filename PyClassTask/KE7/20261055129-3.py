#1
alst=[80,90,85,100,80,75,95]

#2
nine=[]
for i in alst:
    if i >= 90:
        nine.append(str(i))
        continue
print(' '.join(nine))
print(f'{(len(nine)/len(alst)):.2f}')

#3
al=' '.join(map(str,sorted(alst)))
print(al)

#4
a=sorted(alst)
sum=0
del(a[0])
del(a[-1])
for i in a:
    sum+=int(i)
print(f'{sum/5:.2f}')
