
import time
import random

# ==========================================
# SISTEMA DE GESTION DE UNA TIENDA
# ==========================================

# Variables principales

nombre_tienda = "SUPER TIENDA"
dinero = 1000000
ventas_totales = 0
productos_vendidos = 0

productos = [
    {"nombre": "Arroz", "precio": 3000, "cantidad": 20},
    {"nombre": "Leche", "precio": 4500, "cantidad": 15},
    {"nombre": "Pan", "precio": 2000, "cantidad": 30},
    {"nombre": "Huevos", "precio": 12000, "cantidad": 10},
    {"nombre": "Azucar", "precio": 3500, "cantidad": 25},
    {"nombre": "Aceite", "precio": 8000, "cantidad": 12},
    {"nombre": "Cafe", "precio": 6000, "cantidad": 18},
    {"nombre": "Galletas", "precio": 2500, "cantidad": 40}
]

clientes = []
historial_ventas = []

# ==========================================
# FUNCIONES GENERALES
# ==========================================

def linea():
    print("------------------------------------------")


def pausa():
    input("\nPresiona ENTER para continuar...")


def cargar():
    print("\nCargando", end="")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.3)
    print()


def mostrar_bienvenida():
    linea()
    print("       BIENVENIDO A LA SUPER TIENDA")
    linea()
    print("Sistema de administracion y ventas")
    print("Version 1.0")
    linea()


# ==========================================
# FUNCIONES DE PRODUCTOS
# ==========================================

def mostrar_productos():
    linea()
    print("          LISTA DE PRODUCTOS")
    linea()

    for i, producto in enumerate(productos):
        print(f"Codigo: {i + 1}")
        print(f"Nombre: {producto['nombre']}")
        print(f"Precio: ${producto['precio']}")
        print(f"Cantidad disponible: {producto['cantidad']}")
        linea()


def agregar_producto():
    linea()
    print("          AGREGAR PRODUCTO")
    linea()

    nombre = input("Nombre del producto: ")

    try:
        precio = int(input("Precio del producto: "))
        cantidad = int(input("Cantidad inicial: "))

        if precio <= 0 or cantidad < 0:
            print("Los valores ingresados no son validos.")
            return

        nuevo_producto = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }

        productos.append(nuevo_producto)

        print("Producto agregado correctamente.")

    except ValueError:
        print("Debes ingresar numeros validos.")


def eliminar_producto():
    mostrar_productos()

    try:
        codigo = int(input("Codigo del producto que deseas eliminar: "))

        if 1 <= codigo <= len(productos):
            eliminado = productos.pop(codigo - 1)
            print(f"Se elimino {eliminado['nombre']} correctamente.")
        else:
            print("Codigo incorrecto.")

    except ValueError:
        print("Entrada no valida.")


def modificar_producto():
    mostrar_productos()

    try:
        codigo = int(input("Codigo del producto: "))

        if 1 <= codigo <= len(productos):
            producto = productos[codigo - 1]

            print("1. Cambiar nombre")
            print("2. Cambiar precio")
            print("3. Cambiar cantidad")

            opcion = input("Selecciona una opcion: ")

            if opcion == "1":
                producto["nombre"] = input("Nuevo nombre: ")
                print("Nombre actualizado.")

            elif opcion == "2":
                precio = int(input("Nuevo precio: "))

                if precio > 0:
                    producto["precio"] = precio
                    print("Precio actualizado.")
                else:
                    print("El precio debe ser positivo.")

            elif opcion == "3":
                cantidad = int(input("Nueva cantidad: "))

                if cantidad >= 0:
                    producto["cantidad"] = cantidad
                    print("Cantidad actualizada.")
                else:
                    print("Cantidad no valida.")

            else:
                print("Opcion incorrecta.")

        else:
            print("Producto no encontrado.")

    except ValueError:
        print("Debes ingresar un numero.")


def buscar_producto():
    nombre = input("Escribe el nombre del producto: ").lower()

    encontrado = False

    for producto in productos:
        if nombre in producto["nombre"].lower():
            print("\nProducto encontrado:")
            print("Nombre:", producto["nombre"])
            print("Precio:", producto["precio"])
            print("Cantidad:", producto["cantidad"])
            encontrado = True

    if not encontrado:
        print("No se encontraron productos.")


# ==========================================
# FUNCIONES DE VENTAS
# ==========================================

def realizar_venta():
    global dinero
    global ventas_totales
    global productos_vendidos

    carrito = []
    total = 0

    print("\n       SISTEMA DE VENTAS")

    while True:
        mostrar_productos()

        opcion = input(
            "Ingresa el codigo del producto (0 para terminar): "
        )

        if opcion == "0":
            break

        try:
            codigo = int(opcion)

            if codigo < 1 or codigo > len(productos):
                print("Codigo incorrecto.")
                continue

            producto = productos[codigo - 1]

            cantidad = int(input("Cantidad que deseas comprar: "))

            if cantidad <= 0:
                print("Cantidad incorrecta.")
                continue

            if cantidad > producto["cantidad"]:
                print("No hay suficientes unidades.")
                continue

            subtotal = producto["precio"] * cantidad

            carrito.append({
                "nombre": producto["nombre"],
                "cantidad": cantidad,
                "subtotal": subtotal,
                "indice": codigo - 1
            })

            total += subtotal

            print("Producto agregado al carrito.")

        except ValueError:
            print("Debes ingresar numeros.")

    if len(carrito) == 0:
        print("No se realizo ninguna compra.")
        return

    linea()
    print("          FACTURA DE VENTA")
    linea()

    for articulo in carrito:
        print(articulo["nombre"])
        print("Cantidad:", articulo["cantidad"])
        print("Subtotal:", articulo["subtotal"])
        linea()

    print("TOTAL A PAGAR:", total)

    try:
        pago = int(input("Dinero recibido: "))

        if pago < total:
            print("Dinero insuficiente.")
            return

        cambio = pago - total

        for articulo in carrito:
            indice = articulo["indice"]
            productos[indice]["cantidad"] -= articulo["cantidad"]
            productos_vendidos += articulo["cantidad"]

        dinero += total
        ventas_totales += total

        historial_ventas.append({
            "total": total,
            "productos": len(carrito)
        })

        print("\nVENTA REALIZADA")
        print("Total:", total)
        print("Pago:", pago)
        print("Cambio:", cambio)

    except ValueError:
        print("Pago no valido.")


# ==========================================
# FUNCIONES DE CLIENTES
# ==========================================

def registrar_cliente():
    linea()
    print("       REGISTRO DE CLIENTES")
    linea()

    nombre = input("Nombre del cliente: ")
    telefono = input("Telefono: ")
    correo = input("Correo electronico: ")

    cliente = {
        "nombre": nombre,
        "telefono": telefono,
        "correo": correo
    }

    clientes.append(cliente)

    print("Cliente registrado correctamente.")


def mostrar_clientes():
    linea()
    print("          LISTA DE CLIENTES")
    linea()

    if len(clientes) == 0:
        print("No hay clientes registrados.")
        return

    for numero, cliente in enumerate(clientes):
        print("Cliente numero:", numero + 1)
        print("Nombre:", cliente["nombre"])
        print("Telefono:", cliente["telefono"])
        print("Correo:", cliente["correo"])
        linea()


def buscar_cliente():
    nombre = input("Nombre del cliente que buscas: ").lower()

    encontrado = False

    for cliente in clientes:
        if nombre in cliente["nombre"].lower():
            print("Cliente encontrado.")
            print(cliente)
            encontrado = True

    if not encontrado:
        print("Cliente no encontrado.")


# ==========================================
# FUNCIONES FINANCIERAS
# ==========================================

def mostrar_dinero():
    linea()
    print("         INFORMACION FINANCIERA")
    linea()

    print("Dinero inicial: $1.000.000")
    print("Dinero actual:", dinero)
    print("Ventas acumuladas:", ventas_totales)
    print("Productos vendidos:", productos_vendidos)
    print("Numero de ventas:", len(historial_ventas))


def calcular_promedio():
    if len(historial_ventas) == 0:
        print("Todavia no hay ventas.")
        return

    promedio = ventas_totales / len(historial_ventas)

    print("Promedio de ventas:", promedio)


def mostrar_estadisticas():
    linea()
    print("          ESTADISTICAS")
    linea()

    print("Productos disponibles:", len(productos))
    print("Clientes registrados:", len(clientes))
    print("Ventas realizadas:", len(historial_ventas))
    print("Unidades vendidas:", productos_vendidos)
    print("Ingresos totales:", ventas_totales)

    if productos_vendidos > 0:
        print("Promedio de productos por venta:",
              productos_vendidos / max(1, len(historial_ventas)))


# ==========================================
# FUNCIONES DE INVENTARIO
# ==========================================

def revisar_inventario():
    linea()
    print("          REVISION DE INVENTARIO")
    linea()

    for producto in productos:
        if producto["cantidad"] == 0:
            print(producto["nombre"], "- AGOTADO")

        elif producto["cantidad"] <= 5:
            print(producto["nombre"], "- POCA EXISTENCIA")

        else:
            print(producto["nombre"], "- EXISTENCIAS SUFICIENTES")


def reabastecer_producto():
    mostrar_productos()

    try:
        codigo = int(input("Codigo del producto: "))

        if 1 <= codigo <= len(productos):
            cantidad = int(input("Unidades que deseas agregar: "))

            if cantidad > 0:
                productos[codigo - 1]["cantidad"] += cantidad
                print("Inventario actualizado.")
            else:
                print("Cantidad no valida.")

        else:
            print("Codigo incorrecto.")

    except ValueError:
        print("Entrada incorrecta.")


def valor_inventario():
    valor = 0

    for producto in productos:
        valor += producto["precio"] * producto["cantidad"]

    print("Valor total del inventario:", valor)


# ==========================================
# FUNCIONES EXTRA
# ==========================================

def juego_adivinanza():
    print("\nJUEGO DE ADIVINANZA")

    numero = random.randint(1, 20)
    intentos = 5

    while intentos > 0:
        try:
            respuesta = int(input("Adivina el numero entre 1 y 20: "))

            if respuesta == numero:
                print("Felicidades, ganaste.")
                return

            elif respuesta < numero:
                print("El numero es mayor.")

            else:
                print("El numero es menor.")

            intentos -= 1
            print("Intentos restantes:", intentos)

        except ValueError:
            print("Escribe un numero.")

    print("Perdiste. El numero era:", numero)


def calculadora():
    print("\n       CALCULADORA")

    try:
        numero1 = float(input("Primer numero: "))
        numero2 = float(input("Segundo numero: "))

        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Potencia")

        opcion = input("Operacion: ")

        if opcion == "1":
            print("Resultado:", numero1 + numero2)

        elif opcion == "2":
            print("Resultado:", numero1 - numero2)

        elif opcion == "3":
            print("Resultado:", numero1 * numero2)

        elif opcion == "4":
            if numero2 != 0:
                print("Resultado:", numero1 / numero2)
            else:
                print("No se puede dividir entre cero.")

        elif opcion == "5":
            print("Resultado:", numero1 ** numero2)

        else:
            print("Operacion incorrecta.")

    except ValueError:
        print("Debes ingresar numeros validos.")


def mostrar_ayuda():
    linea()
    print("             AYUDA")
    linea()

    print("Este programa permite administrar una tienda.")
    print()
    print("Puedes registrar clientes.")
    print("Puedes agregar productos.")
    print("Puedes eliminar productos.")
    print("Puedes modificar precios.")
    print("Puedes realizar ventas.")
    print("Puedes revisar el inventario.")
    print("Puedes consultar las ganancias.")
    print("Puedes jugar y utilizar la calculadora.")


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu_principal():

    while True:

        print("\n")
        linea()
        print("          ", nombre_tienda)
        print("          MENU PRINCIPAL")
        linea()

        print("1. Mostrar productos")
        print("2. Agregar producto")
        print("3. Eliminar producto")
        print("4. Modificar producto")
        print("5. Buscar producto")
        print("6. Realizar una venta")
        print("7. Registrar cliente")
        print("8. Mostrar clientes")
        print("9. Buscar cliente")
        print("10. Informacion financiera")
        print("11. Estadisticas")
        print("12. Revisar inventario")
        print("13. Reabastecer productos")
        print("14. Valor del inventario")
        print("15. Calcular promedio de ventas")
        print("16. Calculadora")
        print("17. Juego de adivinanza")
        print("18. Mostrar ayuda")
        print("19. Salir")

        linea()

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            mostrar_productos()
            pausa()

        elif opcion == "2":
            agregar_producto()
            pausa()

        elif opcion == "3":
            eliminar_producto()
            pausa()

        elif opcion == "4":
            modificar_producto()
            pausa()

        elif opcion == "5":
            buscar_producto()
            pausa()

        elif opcion == "6":
            realizar_venta()
            pausa()

        elif opcion == "7":
            registrar_cliente()
            pausa()

        elif opcion == "8":
            mostrar_clientes()
            pausa()

        elif opcion == "9":
            buscar_cliente()
            pausa()

        elif opcion == "10":
            mostrar_dinero()
            pausa()

        elif opcion == "11":
            mostrar_estadisticas()
            pausa()

        elif opcion == "12":
            revisar_inventario()
            pausa()

        elif opcion == "13":
            reabastecer_producto()
            pausa()

        elif opcion == "14":
            valor_inventario()
            pausa()

        elif opcion == "15":
            calcular_promedio()
            pausa()

        elif opcion == "16":
            calculadora()
            pausa()

        elif opcion == "17":
            juego_adivinanza()
            pausa()

        elif opcion == "18":
            mostrar_ayuda()
            pausa()

        elif opcion == "19":
            print("\nCerrando el sistema...")
            cargar()
            print("Gracias por utilizar SUPER TIENDA.")
            break

        else:
            print("Opcion incorrecta. Intenta nuevamente.")


# ==========================================
# INICIO DEL PROGRAMA
# ==========================================

if __name__ == "__main__":

    mostrar_bienvenida()

    cargar()

    menu_principal()

    print("\nPROGRAMA FINALIZADO")

