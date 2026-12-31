from math import sqrt
def model(x):
    return 100*sqrt(x/100)

samples = [0,4,16,25,36,64,81,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
