values=[[3,4,5,1],[33,6,1,2]]
x=values[0][0]
for lst in values:
    for element in lst:
        if x > element:
            x=element
print(x)
