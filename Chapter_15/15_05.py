def model(x):
    return x+0.4

samples = [0,0.1,0.5,1,2,5]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
