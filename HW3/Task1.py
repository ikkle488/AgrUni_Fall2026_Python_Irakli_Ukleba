subjects = {
'math' : {'George': 85, 'Salome': 78, 'David': 92},
'physics': {'George': 90, 'David': 75, 'Salome': 88},
'chemistry': {'David': 82, 'George': 80, 'Salome': 91}
}
names = ['George', 'Salome', 'David']
gr_george = {}
gr_salome = {}
gr_david = {}
gr = [gr_george, gr_salome, gr_david]
for i in subjects:
      gr_george[i] = subjects[i]['George']
      gr_salome[i] = subjects[i]['Salome']
      gr_david[i] = subjects[i]['David']

grades = dict(zip(names, gr))
print(grades)



grades_2 = {}
for name in names:
    grades_2[name] = {}
    for subject in subjects:
        grades_2[name][subject] = subjects[subject][name]
print(grades_2)