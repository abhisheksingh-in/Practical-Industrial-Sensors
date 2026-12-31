points = [(0,0), (.5,180), (1,500),
          (1.5,820), (2,1000)]
def litres(h):
    for a,b in zip(points, points[1:]):
        x,y = a
        u,v = b
        if x <= h <= u:
            return y+(v-y)*(h-x)/(u-x)
    raise ValueError("outside table")
print(round(litres(.8), 2))
