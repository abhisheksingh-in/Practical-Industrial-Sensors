def model(x):
    return 3-2*0.8**x

samples = [0,1,2,3,5,8,12]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
