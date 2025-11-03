num = int(input("Enter a Num:"))
def prime(num):
    if num<2:
        return False
    for i in range(2,num):
        if num%i==0:
            return False
    return True
a=num-1
b=num+1
while True:
    if prime(a):
        print(a)
        break
    if prime(b):
        print(b)
        break
    a-=1
    b+=1



