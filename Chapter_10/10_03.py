def model(x):
    return 60000/(2400*x)

samples = [5,10,20,50,100,200]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
