def model(x):
    return 40*(1+0.00393*(x-20))

samples = [0,10,20,30,40,50,60]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
