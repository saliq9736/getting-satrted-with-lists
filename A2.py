
L =[1,5,3,4,5]
print("original list:",L)
count = 0
for i in L:
        count += 1
avg = count/len(L)
print("average:",avg)
L.sort()
print("smallest element is:",L[0])
print("largest element is:",L[-1])