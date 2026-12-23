string_in = input('Please enter a word or a sentence - ')
string_alpha = ''
for i in range(len(string_in)):
    a = string_in[i]
    if a.isalpha() or a == ' ':
        string_alpha += string_in[i]
    else:
        continue
if string_alpha == ''.join(reversed(string_alpha)) :
    print('the sentence or the word is palindrome (spaces are accounted)')
else:
    print('the sentence or the word is NOT palindrome (spaces are accounted)')