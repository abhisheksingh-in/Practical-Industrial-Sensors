def model(x):
    return 24000*x/1000

samples = [0,1,2,3,4,5]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
