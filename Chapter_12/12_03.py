def model(x):
    return 500*(1+0.02*(x-25))

samples = [10,15,20,25,30,35,40]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
