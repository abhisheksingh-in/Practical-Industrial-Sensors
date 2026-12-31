def model(x):
    return 100+0.385*x

samples = [0,10,20,40,60,80,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
