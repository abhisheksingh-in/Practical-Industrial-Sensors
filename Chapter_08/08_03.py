def model(x):
    return 5-343*x/2000

samples = [2,5,10,15,20,25]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
