def model(x):
    return 8*x

samples = [0.25,0.4,0.5,0.7,0.85,1]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
