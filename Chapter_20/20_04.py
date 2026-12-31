def model(x):
    return 12000+350*x

samples = [5,10,20,30,40,50]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
