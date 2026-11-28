import hashlib

TASAS_IMPUESTO = {"AR": 0.21, "UY": 0.22, "CL": 0.19}
DIVISORES_MONEDA = {"USD": 1000, "EUR": 1100}


def calcular_descuento(monto, vip, items, cupon):
    descuento = 0.0
    if monto > 1000:
        descuento = 0.15 if vip else 0.05
    if items >= 10 and cupon:
        descuento += 0.10
    return descuento


def calcular_impuesto(pais):
    return TASAS_IMPUESTO.get(pais, 0)


def convertir_moneda(total, moneda):
    return total / DIVISORES_MONEDA.get(moneda, 1)


def facturar(tipo, monto, vip, items, cupon, pais, moneda):
    if tipo == "C":
        total = monto
    elif tipo in ("A", "B"):
        base = monto * (1 - calcular_descuento(monto, vip, items, cupon))
        total = base * (1 + calcular_impuesto(pais))
        if tipo == "B":
            total += 50
    else:
        total = 0
    return convertir_moneda(total, moneda)


def firmar(texto):
    return hashlib.sha256(texto.encode()).hexdigest()
