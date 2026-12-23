import random
l = random.choices(range(1,5), k=5)
print(l)
final = []
for i in l:
    final +=[i]*i
print(final)
print(len(final))