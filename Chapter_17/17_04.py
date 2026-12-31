def model(x):
    return 100*8/(8+x)

samples = [0,1,2,4,8,16,32]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
