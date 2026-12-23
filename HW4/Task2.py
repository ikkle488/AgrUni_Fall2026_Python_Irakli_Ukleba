def ld(a,b):
    da = []
    db = []
    for i in range(1, a+1):
        if a % i ==0:
            da.append(i)
    for i in range(1, b + 1):
        if b % i == 0:
            db.append(i)
    dab = []
    for i in da:
        if i in db:
            dab.append(i)
    dab.sort()
    print('GCD of '+str(a)+' and '+ str(b)+' is '+str(dab[-1]))

ld(13,1)
ld(897,999)
ld(888, 1110)
ld(301, 27)
ld(64,36)


def ld2(a,b):
    x,y = a, b
    while y != 0:
        x, y = y, x % y
    return print(str(x))
ld2(13,1)
ld2(897,999)
ld2(888, 1110)
ld2(301, 27)
ld2(64,36)
print('built in function for greatest common divisor exist. import math and then math.gcd(a,b) gives direct answer')

