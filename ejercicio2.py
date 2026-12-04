def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")


def leerOpcion():
    opcionElegida = 0
    opcionValida = False

    while not opcionValida:
        entradaOpcion = input("Ingrese una opción: ")
        try:
            opcionElegida = int(entradaOpcion)
            if 1 <= opcionElegida <= 6:
                opcionValida = True
            else:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")

    return opcionElegida


def validarCodigo(codigo):
    if len(codigo) < 6:
        return False

    tieneNumero = False
    for caracter in codigo:
        if caracter == " ":
            return False
        if caracter.isdigit():
            tieneNumero = True

    return tieneNumero


def validarNombre(nombre):
    return nombre.strip() != ""


def validarPlan(plan):
    return plan.upper() in ("A", "B", "C")


def validarMeses(meses):
    return isinstance(meses, int) and 1 <= meses <= 12


def calcularTotal(plan, meses):
    planMayuscula = plan.upper()

    if planMayuscula == "A":
        valorMensual = 40000
        matricula = 0
    elif planMayuscula == "B":
        valorMensual = 32000
        matricula = 10000
    else:
        valorMensual = 25000
        matricula = 10000

    subtotal = valorMensual * meses

    if meses >= 6:
        if planMayuscula in ("A", "B"):
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif meses >= 3:
        if planMayuscula in ("A", "B"):
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5
    else:
        porcentajeDescuento = 0

    descuento = subtotal * porcentajeDescuento // 100
    return subtotal - descuento + matricula


def buscarSocio(lista, codigo):
    codigoBuscado = codigo.lower()
    for indice, socio in enumerate(lista):
        if socio["codigo"].lower() == codigoBuscado:
            return indice
    return -1


def registrarSocio(lista):
    codigoSocio = ""
    codigoValido = False
    while not codigoValido:
        codigoSocio = input("Ingrese código del socio: ")
        if validarCodigo(codigoSocio):
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    if buscarSocio(lista, codigoSocio) != -1:
        print(f"El código '{codigoSocio}' ya se encuentra registrado.")
        return

    nombreSocio = ""
    nombreValido = False
    while not nombreValido:
        nombreSocio = input("Ingrese nombre del socio: ")
        if validarNombre(nombreSocio):
            nombreValido = True
        else:
            print("¡Nombre inválido! No puede estar vacío.")

    planSocio = ""
    planValido = False
    while not planValido:
        planIngresado = input("Ingrese plan (A, B o C): ")
        if validarPlan(planIngresado):
            planSocio = planIngresado.upper()
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    mesesSocio = 0
    mesesValidos = False
    while not mesesValidos:
        entradaMeses = input("Ingrese meses a contratar (1 a 12): ")
        try:
            mesesIngresados = int(entradaMeses)
            if validarMeses(mesesIngresados):
                mesesSocio = mesesIngresados
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    totalPagar = calcularTotal(planSocio, mesesSocio)

    nuevoSocio = {
        "codigo": codigoSocio,
        "nombre": nombreSocio,
        "plan": planSocio,
        "meses": mesesSocio,
        "total": totalPagar,
        "vip": False,
    }

    lista.append(nuevoSocio)
    print(f"Socio registrado con éxito. Total a pagar: ${totalPagar}")


def actualizarVip(lista):
    for socio in lista:
        socio["vip"] = socio["total"] >= 150000


def mostrarSocios(lista):
    actualizarVip(lista)

    if len(lista) == 0:
        print("No hay socios registrados.")
        return

    print("=== LISTA DE SOCIOS ===")
    for indice, socio in enumerate(lista):
        estadoSocio = "VIP" if socio["vip"] else "REGULAR"
        print(f"Código: {socio['codigo']}")
        print(f"Nombre: {socio['nombre']}")
        print(f"Plan: {socio['plan']}")
        print(f"Meses: {socio['meses']}")
        print(f"Total pagado: ${socio['total']}")
        print(f"Estado: {estadoSocio}")
        if indice < len(lista) - 1:
            print("*" * 40)


listaSocios = []
print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

programaActivo = True
while programaActivo:
    mostrarMenu()
    opcion = leerOpcion()

    if opcion == 1:
        registrarSocio(listaSocios)
    elif opcion == 2:
        codigoBuscar = input("Ingrese código a buscar: ")
        posicion = buscarSocio(listaSocios, codigoBuscar)
        if posicion != -1:
            socioEncontrado = listaSocios[posicion]
            print(f"Socio encontrado en la posición {posicion}:")
            print(
                f"Código: {socioEncontrado['codigo']} | "
                f"Nombre: {socioEncontrado['nombre']} | "
                f"Plan: {socioEncontrado['plan']} | "
                f"Meses: {socioEncontrado['meses']} | "
                f"Total: ${socioEncontrado['total']}"
            )
        else:
            print(f"El socio con código '{codigoBuscar}' no se encuentra registrado.")
    elif opcion == 3:
        codigoEliminar = input("Ingrese código del socio a eliminar: ")
        posicion = buscarSocio(listaSocios, codigoEliminar)
        if posicion != -1:
            listaSocios.pop(posicion)
            print("Socio eliminado correctamente.")
        else:
            print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")
    elif opcion == 4:
        actualizarVip(listaSocios)
        print("Estado VIP actualizado.")
    elif opcion == 5:
        mostrarSocios(listaSocios)
    elif opcion == 6:
        print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")
        programaActivo = False