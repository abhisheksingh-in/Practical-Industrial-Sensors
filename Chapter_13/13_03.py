def model(x):
    return 3*x/60

samples = [600,900,1200,1500,1800,2100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
