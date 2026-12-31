from math import sqrt
def model(x):
    return x/sqrt(12)

samples = [0.01,0.02,0.05,0.1,0.2,0.5]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
