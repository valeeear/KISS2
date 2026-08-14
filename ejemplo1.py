precio = 150000
es_miembro = True

if es_miembro == True:
    if precio >= 100000:
        descuento = precio * 0.20
        precio_final = precio - descuento
    else:
        descuento = precio * 0.10
        precio_final = precio - descuento
else:
    if precio >= 100000:
        descuento = precio * 0.05
        precio_final = precio - descuento
    else:
        descuento = 0
        precio_final = precio - descuento

print("Precio final:", precio_final)
