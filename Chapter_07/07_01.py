from math import pi
def model(x):
    return 1000*1.5*pi*(x/2000)**2

samples = [10,15,20,25,32,40]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
