def model(x):
    return 800*x/1e6/0.05

samples = [10,25,50,100,200,400]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
