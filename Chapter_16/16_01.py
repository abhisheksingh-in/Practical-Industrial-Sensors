def model(x):
    return 0.02+(40-0.02)*0.1/x

samples = [1,2,5,10,30,60]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
