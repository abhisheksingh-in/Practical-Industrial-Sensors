def model(x):
    return -(0.2+0.004*x)

samples = [0,10,25,40,60,80,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
