for gain in (250, 180):
    for mv in (-12, -10, 0, 10, 12):
        v = 2.5 + gain * mv / 1000
        clip = not 0 <= v <= 5
        code = round(min(5,max(0,v))*819)
        print(gain, mv, code, clip)
