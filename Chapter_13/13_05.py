from math import log10
def model(x):
    return 20*log10(x/0.02)

samples = [0.2,1,2,5,10,20,40]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
