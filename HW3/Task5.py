string_1 = str(input('Please input the first string - '))
string_2 = str(input('Please input the second string - '))
a = string_1.replace(' ', '')
b = string_2.replace(' ', '')

try:
    for i in b:
        if a.count(i) != b.count(i) :
            s = 0
        else:
            s = 1
        c=1 / s
    for i in a:
        if a.count(i) != b.count(i) :
            s = 0
        else:
            s = 1
        c = 1 / s
    print('YES')
except ZeroDivisionError:
    print('NO')


print('SORT is much easier, found the function afterward')


