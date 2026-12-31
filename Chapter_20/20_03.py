def model(x):
    return 0.75*x+1

samples = [1,2,4,6,8,10,12]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
