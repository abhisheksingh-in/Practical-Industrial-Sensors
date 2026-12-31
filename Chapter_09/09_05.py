def model(x):
    return 4+x

samples = [0,0.1,0.2,0.4,0.6,1]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
