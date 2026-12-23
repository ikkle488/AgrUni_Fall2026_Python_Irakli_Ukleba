rows = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm']
enc = {}
dec = {}
for row in rows:
    for i in range(len(row)):
        nxt = row[(i + 1) % len(row)]
        enc[row[i]] = nxt
        dec[nxt] = row[i]
while True:
    action = input('Enter action (e/d): ')
    if action == 'e' or action == 'd':
        break
text = input('Enter text: ')
table = enc if action == 'e' else dec
result = ''
for ch in text:
    result += table.get(ch, ch)
print(result)
