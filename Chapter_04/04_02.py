from math import sqrt
def model(x):
    return 0.3/sqrt(x)

samples = [1,2,4,8,16,25]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
