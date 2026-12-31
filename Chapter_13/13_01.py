from math import pi
def model(x):
    return (2*pi*x)**2*0.0001

samples = [5,10,20,30,40,50]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
