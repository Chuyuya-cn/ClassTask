

def isPrime(n):
    for i in range(2,int((n**(1/2))+1)):
            if n%i==0:
                return False
    return True

def main(n):
    for i in range(2,int((n/2)+1)):
        if isPrime(i) and isPrime(n-i):
            print(f'{n}={i}+{n-i}')
            break


for j in range(4,401,2):
     main(j)