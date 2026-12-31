def model(x):
    return 18000*x-48000

samples = [0,1,2,3,4,5,6]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
