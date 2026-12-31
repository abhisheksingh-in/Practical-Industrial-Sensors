from math import log
def model(x):
    g = log(x/100)+17.62*25/268.12
    return 243.12*g/(17.62-g)

samples = [30,40,50,60,70,80,90]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
