def model(x):
    return 100*x/10

samples = [-0.2,-0.1,0,0.05,0.1,0.2]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
