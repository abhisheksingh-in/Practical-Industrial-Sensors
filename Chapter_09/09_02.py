def model(x):
    return 8.854*2*0.001*1000/x

samples = [1,2,3,4,5,6]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
