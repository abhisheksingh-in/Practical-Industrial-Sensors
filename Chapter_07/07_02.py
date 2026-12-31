from math import sqrt
def model(x):
    return 100*sqrt(x/25)

samples = [0,1,4,9,16,25]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
