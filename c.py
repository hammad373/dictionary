D={'I1':{'name':'Arjun','class':'X','Age':15,'Subjects':['Math','Science','English']},
   'I2':{'name':'Dima','class':'X','Age':14,'Subjects':['Math','Science','French']}}

for k,v,in D.items():
    print("Student Id :",k)
    print('Student details :')
    for k1,v1 in v.items():
        print(v1)