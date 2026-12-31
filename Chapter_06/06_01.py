def model(x):
    return x+98

samples = [-60,-30,0,30,60,90]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
