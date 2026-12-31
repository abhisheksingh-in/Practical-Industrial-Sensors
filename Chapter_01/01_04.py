from math import exp
def model(x):
    return 50*(1-exp(-x/2))

samples = [0,0.5,1,2,3,4,6]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
