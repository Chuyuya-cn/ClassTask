
max,min=0,0
def main(a):
    n=a
    n=str(n).zfill(4)
    count=0
    while(count<=7):
        count+=1
        list = []
        for i in range(4):
            list.append(n[i])
        list.sort()
        global max, min
        min = int(''.join(map(str, list)))
        max = int(''.join(reversed(list)))
        ans=max-min
        print(f'当i={n}时：'
              f'{max}-{min}={ans}')
        if ans==6174:
            break
        else:n=str(ans).zfill(4)

a=str(input())
main(a)