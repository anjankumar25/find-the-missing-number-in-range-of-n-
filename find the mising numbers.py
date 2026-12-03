a = [1,2,3,4,5,6,9]
b=10
c=[]
d=0
for i in range(1,b):
    if d<len(a):
        if i==a[d]:
            d=d+1
        else:
            c.append(i)
            
print(c)