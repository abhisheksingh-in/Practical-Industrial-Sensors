def model(x):
    return 3*10*x/10

samples = [0,2,4,6,8,10]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
