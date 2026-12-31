from math import exp
def model(x):
    return 1200/(6.112*exp(17.62*x/(243.12+x)))

samples = [15,18,20,22,25,30,35]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
