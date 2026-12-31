def model(x):
    return 15+x

samples = [-30,-20,-10,0,10,20,30]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
