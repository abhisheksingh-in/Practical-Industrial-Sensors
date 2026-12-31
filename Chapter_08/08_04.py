from math import sqrt, pi, acos
def model(x):
    return 100*(acos(1-x)-(1-x)*sqrt(x*(2-x)))/pi

samples = [0,0.25,0.5,0.75,1,1.25,1.5,1.75,2]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
