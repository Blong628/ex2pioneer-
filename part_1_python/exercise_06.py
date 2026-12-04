dem=0
def is_prime(n):
    i=2
    if n<=1:
        return False
    while (i*i<=n):
        if (n%i==0):
            return False
        i=i+1
    return True
for n in range(1001):
    if (is_prime(n)):
        dem=dem+1
print("có ",dem," số nguyên tố từ 0 đến 1000")