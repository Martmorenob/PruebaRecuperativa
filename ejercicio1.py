cantidadCotizaciones = 0
cantidadValida = False

while not cantidadValida:
    entradaCantidad = input("Ingrese cantidad de cotizaciones: ")
    try:
        cantidadCotizaciones = int(entradaCantidad)
        if cantidadCotizaciones > 0:
            cantidadValida = True
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

contadorVip = 0
contadorRegulares = 0
montoTotalCotizado = 0

for numeroCotizacion in range(1, cantidadCotizaciones + 1):
    print(f"--- Cotización {numeroCotizacion} ---")

    codigoSocio = ""
    codigoValido = False
    while not codigoValido:
        codigoSocio = input("Ingrese código del socio: ")
        tieneEspacio = False
        tieneNumero = False

        for caracter in codigoSocio:
            if caracter == " ":
                tieneEspacio = True
            if caracter.isdigit():
                tieneNumero = True

        if len(codigoSocio) >= 6 and not tieneEspacio and tieneNumero:
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    planSocio = ""
    planValido = False
    while not planValido:
        planIngresado = input("Ingrese plan (A, B o C): ")
        if planIngresado.upper() in ("A", "B", "C"):
            planSocio = planIngresado.upper()
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    mesesContratados = 0
    mesesValidos = False
    while not mesesValidos:
        entradaMeses = input("Ingrese meses a contratar (1 a 12): ")
        try:
            mesesContratados = int(entradaMeses)
            if 1 <= mesesContratados <= 12:
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    if planSocio == "A":
        valorMensual = 40000
        matricula = 0
    elif planSocio == "B":
        valorMensual = 32000
        matricula = 10000
    else:
        valorMensual = 25000
        matricula = 10000

    subtotal = valorMensual * mesesContratados

    if mesesContratados >= 6:
        if planSocio in ("A", "B"):
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif mesesContratados >= 3:
        if planSocio in ("A", "B"):
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5
    else:
        porcentajeDescuento = 0

    descuento = subtotal * porcentajeDescuento // 100
    totalPagar = subtotal - descuento + matricula

    if totalPagar >= 150000:
        print(f"Total a pagar: ${totalPagar} - Socio VIP")
        contadorVip += 1
    else:
        print(f"Total a pagar: ${totalPagar} - Socio Regular")
        contadorRegulares += 1

    montoTotalCotizado += totalPagar

print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {contadorVip}")
print(f"Socios regulares: {contadorRegulares}")
print(f"Monto total cotizado: ${montoTotalCotizado}")