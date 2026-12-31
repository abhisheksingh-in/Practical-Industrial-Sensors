from math import exp
def model(x):
    return 100*exp(-x/5)

samples = [0,2,5,10,15,20,30]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
