def model(x):
    return x*60*64/1024

samples = [1,2,4,8,12,24,48]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
