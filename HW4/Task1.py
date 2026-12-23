def prime(n):
        try:
            if n <= 0:
                print('the number is non-positive')
            else:
                d = []
                for i in range(3,n+1):
                    if n%i==0:
                        d.append(i)
                if len(d) <= 1:
                    print('TRUE')
                elif n <= 2:
                    print('TRUE')
                else:
                    print('FALSE')
        except (ValueError, TypeError):
            print('The number is non-integer')

prime(1)
prime(2)
prime(11)
prime(15)
prime(102)
prime(0)
prime(-5)
prime(1.3)

print('\n'+'the next one would take around 10^41,000,000 years to evaluate, trust that its the largest prime, advise not to wait')
prime(2**136279841-1)

