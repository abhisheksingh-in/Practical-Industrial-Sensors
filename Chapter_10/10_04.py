def model(x):
    return 0.42*x

samples = [-5,-3,-1,0,1,3,5]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
