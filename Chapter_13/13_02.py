from math import sqrt
def model(x):
    return x/sqrt(2)

samples = [0,1,2,3,4,5]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
