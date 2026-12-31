def model(x):
    return 5*x/2400

samples = [0,120,240,600,1200,2400]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
