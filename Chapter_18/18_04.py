def model(x):
    return 800*12e-6*x

samples = [0,10,20,30,40,50]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
