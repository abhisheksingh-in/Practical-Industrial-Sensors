def model(x):
    return x if x<32768 else x-65536

samples = [0,16384,32767,32768,49152,65535]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
