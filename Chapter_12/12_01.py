def model(x):
    return 59.16*(7-x)

samples = [4,5,6,7,8,9,10]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
