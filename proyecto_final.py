# Proyecto Boleteria de cine, OE

DESCUENTO = 0.15
TOTAL_PUESTOS = 12

funciones = {
    1: {"nombre": "Aventura", "precio": 16000, "ocupados": []},
    2: {"nombre": "Comedia", "precio": 14000, "ocupados": []},
    3: {"nombre": "Misterio", "precio": 18000, "ocupados": []}
}
compras = []

def pedir_entero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
        except ValueError:
            pass
        print("Ingrese un entero entre", minimo, "y", maximo)


def pedir_cargo():
    while True:
        try:
            cargo = float(input("Cargo adicional por entrada: $"))
            if 0 <= cargo < float("inf"):
                return cargo
        except ValueError:
            pass
        print("Ingrese un valor numerico mayor o igual a cero.")


def pedir_nombre():
    while True:
        nombre = input("Nombre del cliente: ").strip()
        if nombre != "":
            return nombre
        print("El nombre no puede estar vacio.")


def puestos_libres(funcion):
    libres = []
    for puesto in range(1, TOTAL_PUESTOS + 1):
        if puesto not in funcion["ocupados"]:
            libres.append(puesto)
    return libres


def mostrar_funciones():
    for numero in funciones:
        funcion = funciones[numero]
        print(numero, "-", funcion["nombre"], "- $", funcion["precio"])
        print("Puestos disponibles:", puestos_libres(funcion))


def calcular_total(precio, cantidad, cargo):
    subtotal = (precio + cargo) * cantidad
    descuento = 0
    if cantidad >= 4:
        descuento = subtotal * DESCUENTO
    total = round(subtotal - descuento, 2)
    return subtotal, descuento, total


def mostrar_compra(compra):
    print("\nCompra numero:", compra["numero"])
    print("Cliente:", compra["cliente"])
    print("Funcion:", funciones[compra["funcion"]]["nombre"])
    print("Cantidad:", len(compra["puestos"]))
    print("Puestos:", compra["puestos"])
    print(f'Cargo por entrada: ${compra["cargo"]:,.2f}')
    print(f'Subtotal: ${compra["subtotal"]:,.2f}')
    print(f'Descuento: ${compra["descuento"]:,.2f}')
    print(f'Total: ${compra["total"]:,.2f}')
    if compra["vigente"]:
        print("Estado: Vigente")
    else:
        print("Estado: Cancelada")


def registrar_compra():
    mostrar_funciones()
    numero_funcion = pedir_entero("Seleccione la funcion: ", 1, 3)
    funcion = funciones[numero_funcion]
    libres = puestos_libres(funcion)
    if len(libres) == 0:
        print("No hay puestos disponibles.")
        return
    cliente = pedir_nombre()
    cantidad = pedir_entero("Cantidad de entradas: ", 1, len(libres))
    puestos = []
    while len(puestos) < cantidad:
        print("Disponibles:", libres)
        puesto = pedir_entero("Seleccione un puesto: ", 1, TOTAL_PUESTOS)
        if puesto in libres:
            puestos.append(puesto)
            libres.remove(puesto)
        else:
            print("Ese puesto no esta disponible.")
    cargo = pedir_cargo()
    subtotal, descuento, total = calcular_total(funcion["precio"], cantidad, cargo)
    compra = {"numero": len(compras) + 1, "cliente": cliente,
              "funcion": numero_funcion, "puestos": puestos,
              "cargo": cargo, "subtotal": subtotal, "descuento": descuento,
              "total": total, "vigente": True}
    compras.append(compra)
    for puesto in puestos:
        funcion["ocupados"].append(puesto)
    print("Compra registrada correctamente.")
    mostrar_compra(compra)


def consultar_compras():
    if len(compras) == 0:
        print("No hay compras registradas.")
    for compra in compras:
        mostrar_compra(compra)


def buscar_cliente():
    nombre = pedir_nombre().lower()
    encontrado = False
    for compra in compras:
        if nombre in compra["cliente"].lower():
            mostrar_compra(compra)
            encontrado = True
    if not encontrado:
        print("No se encontraron compras.")


def buscar_numero():
    if len(compras) == 0:
        print("No hay compras registradas.")
        return None
    numero = pedir_entero("Numero de compra: ", 1, len(compras))
    for compra in compras:
        if compra["numero"] == numero:
            return compra
    return None


def modificar_cliente():
    compra = buscar_numero()
    if compra is None:
        return
    if not compra["vigente"]:
        print("La compra esta cancelada.")
        return
    print("Antes:", compra["cliente"])
    compra["cliente"] = pedir_nombre()
    print("Despues:", compra["cliente"])


def cancelar_compra():
    compra = buscar_numero()
    if compra is None:
        return
    if not compra["vigente"]:
        print("La compra ya fue cancelada.")
        return
    funcion = funciones[compra["funcion"]]
    print("ANTES DE CANCELAR:")
    mostrar_compra(compra)
    print("Puestos libres:", puestos_libres(funcion))
    for puesto in compra["puestos"]:
        funcion["ocupados"].remove(puesto)
    compra["vigente"] = False
    print("DESPUES DE CANCELAR:")
    mostrar_compra(compra)
    print("Puestos libres:", puestos_libres(funcion))


def resumen():
    for numero in funciones:
        funcion = funciones[numero]
        entradas = 0
        recaudo = 0
        for compra in compras:
            if compra["funcion"] == numero and compra["vigente"]:
                entradas += len(compra["puestos"])
                recaudo += compra["total"]
        print("\nFuncion:", funcion["nombre"])
        print("Entradas vigentes:", entradas)
        print("Cantidad de puestos libres:", len(puestos_libres(funcion)))
        print("Puestos libres:", puestos_libres(funcion))
        print(f"Recaudo vigente: ${recaudo:,.2f}")


def menu():
    while True:
        print("\n====== SISTEMA BOLETERIA DE CINE ======")
        print("1. Mostrar funciones y puestos")
        print("2. Registrar compra")
        print("3. Consultar compras")
        print("4. Buscar compra por cliente")
        print("5. Modificar nombre del cliente")
        print("6. Cancelar compra")
        print("7. Resumen por funcion")
        print("8. Salir")
        opcion = pedir_entero("Seleccione una opcion: ", 1, 8)
        if opcion == 1:
            mostrar_funciones()
        elif opcion == 2:
            registrar_compra()
        elif opcion == 3:
            consultar_compras()
        elif opcion == 4:
            buscar_cliente()
        elif opcion == 5:
            modificar_cliente()
        elif opcion == 6:
            cancelar_compra()
        elif opcion == 7:
            resumen()
        else:
            print("Gracias por utilizar el sistema.")
            break

if __name__ == "__main__":
    menu()
