rows = [(0,4,0,0), (25,8,25,50),
        (64,14.24,64,80), (100,20,100,100)]
names = ["input","PLC","display"]
for ref,ma,plc,view in rows:
    v = [ref,(ma-4)*6.25,plc,view]
    bad = [k for k,a,b in
           zip(names,v,v[1:]) if abs(a-b)>.2]
    print(ref, bad[:1] or "consistent")
