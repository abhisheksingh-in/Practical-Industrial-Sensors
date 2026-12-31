def model(x):
    return 18000*x/1000

samples = [0,0.5,1,1.5,2,3]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
