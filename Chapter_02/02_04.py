from math import sqrt
def model(x):
    return 1/sqrt(1+(x/10)**2)

samples = [0,5,10,20,40,80,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
