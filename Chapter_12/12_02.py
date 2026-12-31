def model(x):
    return 59.16*(x+273.15)/298.15

samples = [5,15,25,35,45,55]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
