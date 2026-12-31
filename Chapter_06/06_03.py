def model(x):
    return 210-x

samples = [180,185,190,195,200,205]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
