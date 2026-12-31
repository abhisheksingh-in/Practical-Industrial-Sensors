row = [200,150,50,20,30,70,170,200]
edges = []
for i,(a,b) in enumerate(zip(row,row[1:])):
    if min(a,b) <= 100 < max(a,b):
        edges.append(i+(100-a)/(b-a))
if len(edges) != 2:
    raise ValueError("ambiguous slot")
print(edges)
print(round((edges[1]-edges[0])*.05,4))
