def calcular_descuento(monto, es_cliente_vip, cantidad_items, cupon_valido):
    descuento = 0
    if monto > 1000:
        if es_cliente_vip:
            descuento = 0.15
        else:
            descuento = 0.05
    if cantidad_items >= 10 and cupon_valido:
        descuento += 0.10
    return monto * (1 - descuento)
