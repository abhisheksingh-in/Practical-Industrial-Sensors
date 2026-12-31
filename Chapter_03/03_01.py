def model(x):
    return 12*(x-4)/16

samples = [4,6,8,12,16,20]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
