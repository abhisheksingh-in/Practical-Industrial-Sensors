def model(x):
    return x*(8+12+5)

samples = [1,5,10,15,20,25]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
