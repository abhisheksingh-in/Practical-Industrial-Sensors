def model(x):
    return 1/x

samples = [0.1,0.2,0.5,1,2,4]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
