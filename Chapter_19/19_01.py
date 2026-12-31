def model(x):
    return 4+0.16*x

samples = [0,10,25,50,75,90,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
