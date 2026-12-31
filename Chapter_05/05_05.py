from math import exp
def model(x):
    return 10*exp(3950*(1/(x+273.15)-1/298.15))

samples = [0,10,20,25,35,50,70]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
