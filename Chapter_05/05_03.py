def model(x):
    return x*x*110/1000/2

samples = [0.1,0.25,0.5,1,1.5,2]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
