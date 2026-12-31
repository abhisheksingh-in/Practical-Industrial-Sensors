held = 0.0
for n, bag in enumerate([48.7, 50.8, 50.5], 1):
    held += 50 - bag
    print(n, f"{held:.2f} kg retained")
