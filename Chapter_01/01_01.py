def model(x):
    return 50-x

samples = [0,0.2,0.5,1,1.3,2]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
