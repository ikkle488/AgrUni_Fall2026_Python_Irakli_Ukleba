def list(l1,l2, opt='false'):
    for i in range(len(l1)):
         for j in range(len(l2)):
             if l1[i] <= l2[-1]:
                 if l1[i] <= l2[j]:
                     l2.insert(j,l1[i])
                     break
             if l1[i] > l2[-1]:
                 l2.append(l1[i])
                 break
    if opt == 'true':
        l2.reverse()


    print(l2)
list([1,2,2,3,11],[1,2,4,5,8,9])
list([22,23], [1,2,3])
list([1,10,25], [1,2,3])
list([1,2,2,3,11],[1,2,4,5,8,9], 'true')