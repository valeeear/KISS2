precio = 150000
es_miembro = True

if es_miembro and precio >= 100000:
    descuento = 0.20
elif es_miembro:
    descuento = 0.10
elif precio >= 100000:
    descuento = 0.05
else:
    descuento = 0

precio_final = precio * (1 - descuento)

print("Precio final:", precio_final)
