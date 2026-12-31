def model(x):
    return x*12800*2/1000

samples = [1,2,3,4,6,8]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
