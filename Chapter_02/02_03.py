def model(x):
    return x*1e6/10**(100/20)

samples = [0,1,2,3,4,5]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
