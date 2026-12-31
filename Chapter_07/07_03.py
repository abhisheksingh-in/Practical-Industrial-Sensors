def model(x):
    return 1000*0.1*0.05*x

samples = [-2,-1,0,1,2,3]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
