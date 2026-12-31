from math import sqrt
def model(x):
    return sqrt(0.05-0.04*x)

samples = [-1,-0.5,0,0.5,0.9,1]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
