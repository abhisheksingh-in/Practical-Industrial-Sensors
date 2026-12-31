def model(x):
    return 1-abs(x)-0.3

samples = [0,0.2,0.4,0.6,0.8,1]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
