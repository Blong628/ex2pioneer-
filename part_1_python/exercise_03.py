n=0
c=0
for i in range(1,101):
    print(i)
    n=n+i
    if(i%2==0):
        c=c+i
print("tổng các số từ 1 đến 100 là:", n)
print("tổng các số chẵn từ 1 đến 100 là:", c)
a=int(input("nhập số nguyên a: "))
for i in range(1,11):
    print(f"{a} * {i} = {a * i}")