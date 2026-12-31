def model(x):
    return 2*x/0.385

samples = [0,0.1,0.25,0.5,0.75,1]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
