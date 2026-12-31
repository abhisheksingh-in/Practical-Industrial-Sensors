from math import pi
def model(x):
    return 200000*pi*(x/2000)**2

samples = [5,10,15,20,25,30]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
