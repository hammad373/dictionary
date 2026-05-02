D = {'Codingal': 2, 'is' : 1, 'best' : 3, 'for' : 2, 'Coding' : 10}



n = int(input("Enter n :"))



res = 0
for k in D.keys():
    if D[k] == n:
        res = res+1 

print("Frequency of",n , "is :",res)