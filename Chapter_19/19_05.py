def model(x):
    return int(abs(x)>=0.4)

samples = [0,0.1,0.2,0.3,0.4,0.5,0.6]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
