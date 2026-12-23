while True:
    try:
        count = int(input('შეიყვანეთ ანტურალური რიცხვი ნაკლები 100-ზე: ' ))
        if count < 100 and count > 0:
            fib = []
            for i in range(count):
                if i == 0:
                    fib.append(0)
                elif i == 1:
                    fib.append(1)
                else:
                    fib.append(fib[i-1] + fib[i-2])

            print(fib)
            break
        else:
            print('შეიყვანეთ ნარუტალური რიცხვი 0-იდან 100-მდე')
    except ValueError:
        print('შეიყვანეთ ნარუტალური რიცხვი 0-იდან 100-მდე')