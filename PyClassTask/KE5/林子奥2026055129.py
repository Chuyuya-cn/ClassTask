from idlelib import replace

m=str(input())
n=''
count,countt=0,0
for i in m:
    if i=="*":
        count+=1
    else:break

for i in range(len(m),-1,-1):
    if m[i-1]=="*":
        countt+=1
    else:break

counttt=len(m)-countt


for i in range(count,counttt):
    if m[i]== "*":
        pass
    else:n+=m[i]


s=m[:count]+n+m[counttt:]
print(s)
