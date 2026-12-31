from math import log
rows = [(25,80,19),(25,60,20),(22,90,20)]
for t,rh,wall in rows:
    g = log(rh/100)+17.62*t/(243.12+t)
    dew = 243.12*g/(17.62-g)
    print(t, rh, round(wall-dew,2))
