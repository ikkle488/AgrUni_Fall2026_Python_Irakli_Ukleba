import random
import math
def fun(n):
    counter = 0
    for i in range(n):
        a = random.random()
        b = random.random()
        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1
    print(4 * counter / n)

fun(10)
fun(1000)
fun(100000)
fun(10000000)

print('with increase of n, the fun approximate to pi. the reason being that a and b from 0 to 1 creates '+ '\n'
      + 'the area of square with side 1 and the if function creates the circle quadrant area with radius of 1' + '\n'
      +'and gives +1 value if the point is within the circle, in the print operation the probability of the function' '\n'
       'is calculated and multiplied by 4 that gives the pi ratio since the area of quadrant circle is pi*r^2/4')
