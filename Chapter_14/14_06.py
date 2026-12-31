rows = [("A","V1","R1"), ("B","","R2"),
        ("C","V3",""), ("D","","")]
fields = ["requirement","validation","restore"]
for row in rows:
    gaps = [k for k,v in zip(fields,row)
            if not v.strip()]
    print(row[0], gaps or "fields present")
