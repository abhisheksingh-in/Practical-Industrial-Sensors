def model(x):
    return x*250/1000

samples = [4,8,12,16,20,22]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
