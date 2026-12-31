def model(x):
    return 998*9.81*x/1000

samples = [0,0.5,1,2,3,4]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
