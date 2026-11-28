import hashlib


def facturar(tipo, monto, vip, items, cupon, pais, moneda):
    if tipo == "A":
        if monto > 1000:
            if vip:
                d = 0.15
            else:
                d = 0.05
        else:
            d = 0
        if items >= 10 and cupon:
            d = d + 0.10
        if pais == "AR":
            imp = 0.21
        elif pais == "UY":
            imp = 0.22
        elif pais == "CL":
            imp = 0.19
        else:
            imp = 0
        total = monto * (1 - d) * (1 + imp)
    elif tipo == "B":
        if monto > 1000:
            if vip:
                d = 0.15
            else:
                d = 0.05
        else:
            d = 0
        if items >= 10 and cupon:
            d = d + 0.10
        if pais == "AR":
            imp = 0.21
        elif pais == "UY":
            imp = 0.22
        elif pais == "CL":
            imp = 0.19
        else:
            imp = 0
        total = monto * (1 - d) * (1 + imp) + 50
    elif tipo == "C":
        total = monto
    else:
        total = 0
    if moneda == "USD":
        total = total / 1000
    elif moneda == "EUR":
        total = total / 1100
    return total


def firmar(texto):
    return hashlib.md5(texto.encode()).hexdigest()
