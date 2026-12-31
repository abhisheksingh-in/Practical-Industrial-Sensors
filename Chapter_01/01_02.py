def model(x):
    return 2*5*x/50

samples = [0,10,20,30,40,50]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
