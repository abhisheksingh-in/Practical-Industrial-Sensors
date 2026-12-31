def model(x):
    return x-40001

samples = [40001,40002,40005,40010,40016]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
