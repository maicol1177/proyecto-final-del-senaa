
import random
import time
import datetime
import math
import string
import statistics
import json

# ==================================================
#       SUPER SISTEMA DE SUPERMERCADO PYTHON
# ==================================================

print("=" * 60)
print("          BIENVENIDO AL SUPERMERCADO")
print("=" * 60)

time.sleep(1)

# ==================================================
# VARIABLES PRINCIPALES
# ==================================================

nombre_tienda = "SUPERMERCADO PYTHON"
propietario = "Administrador"

dinero = 5000000
ganancias = 0
gastos = 0
total_ventas = 0

clientes_atendidos = 0
empleados_contratados = 0
productos_vendidos = 0

# ==================================================
# INVENTARIO
# ==================================================

inventario = {
    "Arroz": {"precio": 5000, "cantidad": 50},
    "Leche": {"precio": 4000, "cantidad": 30},
    "Pan": {"precio": 2000, "cantidad": 40},
    "Huevos": {"precio": 12000, "cantidad": 20},
    "Azucar": {"precio": 3500, "cantidad": 25},
    "Cafe": {"precio": 8000, "cantidad": 15},
    "Gaseosa": {"precio": 3000, "cantidad": 35},
    "Agua": {"precio": 1500, "cantidad": 60},
    "Queso": {"precio": 7000, "cantidad": 18},
    "Chocolate": {"precio": 4500, "cantidad": 22},
    "Sal": {"precio": 1800, "cantidad": 30},
    "Aceite": {"precio": 9000, "cantidad": 20},
    "Harina": {"precio": 3000, "cantidad": 25},
    "Jabon": {"precio": 2500, "cantidad": 40},
    "Pasta": {"precio": 3500, "cantidad": 30}
}

# ==================================================
# LISTAS DEL SISTEMA
# ==================================================

clientes = []
empleados = []
ventas = []
proveedores = []
gastos_registrados = []
historial = []

# ==================================================
# FUNCIONES GENERALES
# ==================================================

def titulo(texto):

    print("\n" + "=" * 60)
    print(texto.center(60))
    print("=" * 60)


def pausa():

    input("\nPresiona ENTER para continuar...")


def moneda(valor):

    return "$" + format(valor, ",.2f")


def cargar():

    print("Cargando", end="")

    for i in range(3):

        time.sleep(0.5)
        print(".", end="")

    print()


def pedir_entero(mensaje):

    try:

        numero = int(input(mensaje))
        return numero

    except ValueError:

        print("Debes escribir un numero.")
        return None


def pedir_decimal(mensaje):

    try:

        numero = float(input(mensaje))
        return numero

    except ValueError:

        print("Numero incorrecto.")
        return None


def confirmar():

    respuesta = input("¿Deseas continuar? (s/n): ")

    return respuesta.lower() == "s"


def guardar_historial(mensaje):

    fecha = datetime.datetime.now()

    historial.append({
        "fecha": fecha.strftime("%d/%m/%Y %H:%M"),
        "mensaje": mensaje
    })


# ==================================================
# FUNCION 1: MOSTRAR INVENTARIO
# ==================================================

def mostrar_inventario():

    titulo("INVENTARIO GENERAL")

    for nombre, datos in inventario.items():

        print("--------------------------------")

        print("Producto:", nombre)

        print("Precio:", moneda(datos["precio"]))

        print("Cantidad:", datos["cantidad"])


# ==================================================
# FUNCION 2: REGISTRAR PRODUCTO
# ==================================================

def registrar_producto():

    titulo("REGISTRAR PRODUCTO")

    nombre = input("Nombre del producto: ").strip().title()

    if nombre == "":

        print("El nombre no puede estar vacio.")
        return

    if nombre in inventario:

        print("El producto ya existe.")
        return

    precio = pedir_decimal("Precio: ")

    cantidad = pedir_entero("Cantidad: ")

    if precio is None or cantidad is None:
        return

    if precio <= 0 or cantidad < 0:

        print("Datos incorrectos.")
        return

    inventario[nombre] = {

        "precio": precio,
        "cantidad": cantidad

    }

    guardar_historial("Producto registrado: " + nombre)

    print("Producto registrado correctamente.")


# ==================================================
# FUNCION 3: ELIMINAR PRODUCTO
# ==================================================

def eliminar_producto():

    titulo("ELIMINAR PRODUCTO")

    nombre = input("Nombre: ").strip().title()

    if nombre in inventario:

        del inventario[nombre]

        print("Producto eliminado.")

        guardar_historial("Producto eliminado: " + nombre)

    else:

        print("Producto no encontrado.")


# ==================================================
# FUNCION 4: MODIFICAR PRECIO
# ==================================================

def modificar_precio():

    titulo("MODIFICAR PRECIO")

    nombre = input("Producto: ").strip().title()

    if nombre not in inventario:

        print("Producto inexistente.")
        return

    print("Precio actual:", inventario[nombre]["precio"])

    nuevo = pedir_decimal("Nuevo precio: ")

    if nuevo is not None and nuevo > 0:

        inventario[nombre]["precio"] = nuevo

        print("Precio modificado.")

    else:

        print("Precio incorrecto.")


# ==================================================
# FUNCION 5: AGREGAR EXISTENCIAS
# ==================================================

def agregar_existencias():

    titulo("AGREGAR EXISTENCIAS")

    nombre = input("Producto: ").strip().title()

    if nombre not in inventario:

        print("Producto inexistente.")
        return

    cantidad = pedir_entero("Cantidad que deseas agregar: ")

    if cantidad is not None and cantidad > 0:

        inventario[nombre]["cantidad"] += cantidad

        print("Existencias actualizadas.")

    else:

        print("Cantidad incorrecta.")


# ==================================================
# FUNCION 6: BUSCAR PRODUCTO
# ==================================================

def buscar_producto():

    titulo("BUSCADOR DE PRODUCTOS")

    busqueda = input("Nombre del producto: ").lower()

    encontrados = 0

    for nombre, datos in inventario.items():

        if busqueda in nombre.lower():

            print("\nProducto:", nombre)

            print("Precio:", moneda(datos["precio"]))

            print("Cantidad:", datos["cantidad"])

            encontrados += 1

    print("\nResultados:", encontrados)


# ==================================================
# FUNCION 7: PRODUCTOS AGOTADOS
# ==================================================

def productos_agotados():

    titulo("PRODUCTOS AGOTADOS")

    encontrados = False

    for nombre, datos in inventario.items():

        if datos["cantidad"] == 0:

            print("Agotado:", nombre)

            encontrados = True

    if not encontrados:

        print("No existen productos agotados.")


# ==================================================
# FUNCION 8: PRODUCTOS CON POCO INVENTARIO
# ==================================================

def poco_inventario():

    titulo("ALERTA DE INVENTARIO")

    for nombre, datos in inventario.items():

        if datos["cantidad"] <= 5:

            print("ADVERTENCIA:", nombre)

            print("Cantidad disponible:", datos["cantidad"])


# ==================================================
# FIN DE LA PARTE 1
# ==================================================


# ==================================================
# FUNCION 9: REALIZAR VENTA
# ==================================================

def realizar_venta():

    global dinero
    global ganancias
    global total_ventas
    global clientes_atendidos
    global productos_vendidos

    titulo("SISTEMA DE VENTAS")

    cliente = input("Nombre del cliente: ")

    carrito = []
    total = 0

    while True:

        print("\nPRODUCTOS DISPONIBLES")

        for nombre, datos in inventario.items():

            print(
                nombre,
                "-",
                moneda(datos["precio"]),
                "- Stock:",
                datos["cantidad"]
            )

        producto = input(
            "\nProducto (FIN para terminar): "
        ).strip().title()

        if producto == "Fin":
            break

        if producto not in inventario:

            print("Producto no encontrado.")
            continue

        cantidad = pedir_entero("Cantidad: ")

        if cantidad is None or cantidad <= 0:

            print("Cantidad incorrecta.")
            continue

        if cantidad > inventario[producto]["cantidad"]:

            print("No hay suficiente inventario.")
            continue

        precio = inventario[producto]["precio"]

        subtotal = precio * cantidad

        carrito.append({
            "nombre": producto,
            "cantidad": cantidad,
            "precio": precio,
            "subtotal": subtotal
        })

        inventario[producto]["cantidad"] -= cantidad

        total += subtotal

        print("Producto agregado correctamente.")

    if not carrito:

        print("No se realizó ninguna venta.")
        return

    descuento = 0

    if total >= 100000:

        descuento = total * 0.10

    total_final = total - descuento

    titulo("FACTURA DE COMPRA")

    print("Cliente:", cliente)

    for producto in carrito:

        print(
            producto["nombre"],
            "x",
            producto["cantidad"],
            "=",
            moneda(producto["subtotal"])
        )

    print("--------------------------------")

    print("Subtotal:", moneda(total))

    print("Descuento:", moneda(descuento))

    print("TOTAL:", moneda(total_final))

    if confirmar():

        dinero += total_final

        ganancias += total_final

        total_ventas += total_final

        clientes_atendidos += 1

        for producto in carrito:

            productos_vendidos += producto["cantidad"]

        ventas.append({

            "cliente": cliente,
            "productos": carrito,
            "total": total_final

        })

        guardar_historial("Venta realizada a " + cliente)

        print("VENTA COMPLETADA.")

    else:

        for producto in carrito:

            inventario[producto["nombre"]]["cantidad"] += producto["cantidad"]

        print("Venta cancelada.")


# ==================================================
# FUNCION 10: HISTORIAL DE VENTAS
# ==================================================

def historial_ventas():

    titulo("HISTORIAL DE VENTAS")

    if not ventas:

        print("No existen ventas.")
        return

    for i, venta in enumerate(ventas):

        print("\nVENTA NUMERO:", i + 1)

        print("Cliente:", venta["cliente"])

        print("Total:", moneda(venta["total"]))

        print("Productos:")

        for producto in venta["productos"]:

            print(
                producto["nombre"],
                "Cantidad:",
                producto["cantidad"]
            )


# ==================================================
# FUNCION 11: REGISTRAR CLIENTE
# ==================================================

def registrar_cliente():

    titulo("REGISTRO DE CLIENTES")

    nombre = input("Nombre completo: ")

    telefono = input("Telefono: ")

    correo = input("Correo electronico: ")

    clientes.append({

        "nombre": nombre,
        "telefono": telefono,
        "correo": correo

    })

    print("Cliente registrado.")

    guardar_historial("Cliente registrado: " + nombre)


# ==================================================
# FUNCION 12: MOSTRAR CLIENTES
# ==================================================

def mostrar_clientes():

    titulo("LISTA DE CLIENTES")

    if not clientes:

        print("No hay clientes registrados.")
        return

    for i, cliente in enumerate(clientes):

        print("\nCliente:", i + 1)

        print("Nombre:", cliente["nombre"])

        print("Telefono:", cliente["telefono"])

        print("Correo:", cliente["correo"])


# ==================================================
# FUNCION 13: BUSCAR CLIENTE
# ==================================================

def buscar_cliente():

    titulo("BUSCAR CLIENTE")

    nombre = input("Nombre del cliente: ").lower()

    encontrado = False

    for cliente in clientes:

        if nombre in cliente["nombre"].lower():

            print("Cliente encontrado.")

            print("Nombre:", cliente["nombre"])

            print("Telefono:", cliente["telefono"])

            print("Correo:", cliente["correo"])

            encontrado = True

    if not encontrado:

        print("Cliente no encontrado.")


# ==================================================
# FUNCION 14: ELIMINAR CLIENTE
# ==================================================

def eliminar_cliente():

    titulo("ELIMINAR CLIENTE")

    nombre = input("Nombre del cliente: ").lower()

    for cliente in clientes:

        if cliente["nombre"].lower() == nombre:

            clientes.remove(cliente)

            print("Cliente eliminado.")

            return

    print("No se encontró el cliente.")


# ==================================================
# FUNCION 15: REGISTRAR EMPLEADO
# ==================================================

def registrar_empleado():

    global empleados_contratados

    titulo("REGISTRO DE EMPLEADOS")

    nombre = input("Nombre del empleado: ")

    cargo = input("Cargo: ")

    salario = pedir_decimal("Salario: ")

    if salario is None or salario < 0:
        return

    empleados.append({

        "nombre": nombre,
        "cargo": cargo,
        "salario": salario

    })

    empleados_contratados += 1

    print("Empleado registrado correctamente.")

    guardar_historial("Empleado contratado: " + nombre)


# ==================================================
# FUNCION 16: MOSTRAR EMPLEADOS
# ==================================================

def mostrar_empleados():

    titulo("LISTA DE EMPLEADOS")

    if not empleados:

        print("No hay empleados.")
        return

    for i, empleado in enumerate(empleados):

        print("\nEmpleado:", i + 1)

        print("Nombre:", empleado["nombre"])

        print("Cargo:", empleado["cargo"])

        print("Salario:", moneda(empleado["salario"]))


# ==================================================
# FUNCION 17: ELIMINAR EMPLEADO
# ==================================================

def eliminar_empleado():

    titulo("ELIMINAR EMPLEADO")

    nombre = input("Nombre: ").lower()

    for empleado in empleados:

        if empleado["nombre"].lower() == nombre:

            empleados.remove(empleado)

            print("Empleado eliminado.")

            return

    print("Empleado no encontrado.")


# ==================================================
# FUNCION 18: CALCULAR NOMINA
# ==================================================

def calcular_nomina():

    titulo("CALCULO DE NOMINA")

    if not empleados:

        print("No hay empleados registrados.")
        return

    total = 0

    for empleado in empleados:

        print(
            empleado["nombre"],
            "-",
            moneda(empleado["salario"])
        )

        total += empleado["salario"]

    print("--------------------------------")

    print("TOTAL DE NOMINA:", moneda(total))


# ==================================================
# FUNCION 19: REGISTRAR PROVEEDOR
# ==================================================

def registrar_proveedor():

    titulo("REGISTRAR PROVEEDOR")

    nombre = input("Nombre de la empresa: ")

    telefono = input("Telefono: ")

    producto = input("Producto que suministra: ")

    proveedores.append({

        "nombre": nombre,
        "telefono": telefono,
        "producto": producto

    })

    print("Proveedor registrado.")

    guardar_historial("Proveedor registrado: " + nombre)


# ==================================================
# FUNCION 20: MOSTRAR PROVEEDORES
# ==================================================

def mostrar_proveedores():

    titulo("LISTA DE PROVEEDORES")

    if not proveedores:

        print("No existen proveedores.")
        return

    for proveedor in proveedores:

        print("\nEmpresa:", proveedor["nombre"])

        print("Telefono:", proveedor["telefono"])

        print("Producto:", proveedor["producto"])


# ==================================================
# FUNCION 21: REGISTRAR GASTOS
# ==================================================

def registrar_gasto():

    global dinero
    global gastos

    titulo("REGISTRAR GASTO")

    descripcion = input("Descripcion del gasto: ")

    cantidad = pedir_decimal("Valor del gasto: ")

    if cantidad is None or cantidad <= 0:
        return

    if cantidad > dinero:

        print("No hay suficiente dinero.")
        return

    dinero -= cantidad

    gastos += cantidad

    gastos_registrados.append({

        "descripcion": descripcion,
        "cantidad": cantidad

    })

    guardar_historial("Gasto registrado: " + descripcion)

    print("Gasto registrado correctamente.")


# ==================================================
# FUNCION 22: MOSTRAR GASTOS
# ==================================================

def mostrar_gastos():

    titulo("HISTORIAL DE GASTOS")

    if not gastos_registrados:

        print("No hay gastos registrados.")
        return

    for gasto in gastos_registrados:

        print("\nDescripcion:", gasto["descripcion"])

        print("Cantidad:", moneda(gasto["cantidad"]))

    print("--------------------------------")

    print("TOTAL GASTADO:", moneda(gastos))


# ==================================================
# FIN DE LA PARTE 2
# ==================================================


# ==================================================
# FUNCION 23: ESTADISTICAS GENERALES
# ==================================================

def estadisticas():

    titulo("ESTADISTICAS GENERALES")

    print("Nombre:", nombre_tienda)

    print("Dinero disponible:", moneda(dinero))

    print("Ganancias:", moneda(ganancias))

    print("Gastos:", moneda(gastos))

    print("Total de ventas:", moneda(total_ventas))

    print("Ventas realizadas:", len(ventas))

    print("Clientes registrados:", len(clientes))

    print("Clientes atendidos:", clientes_atendidos)

    print("Empleados:", len(empleados))

    print("Productos:", len(inventario))

    print("Proveedores:", len(proveedores))

    print("Productos vendidos:", productos_vendidos)

    if ventas:

        promedio = total_ventas / len(ventas)

        print("Promedio por venta:", moneda(promedio))


# ==================================================
# FUNCION 24: CALCULADORA
# ==================================================

def calculadora():

    titulo("CALCULADORA")

    numero1 = pedir_decimal("Primer numero: ")

    numero2 = pedir_decimal("Segundo numero: ")

    if numero1 is None or numero2 is None:
        return

    print("\n1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raiz cuadrada del primero")

    opcion = input("Selecciona: ")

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

            print("No se puede dividir por cero.")

    elif opcion == "5":

        print("Resultado:", numero1 ** numero2)

    elif opcion == "6":

        if numero1 >= 0:

            print("Resultado:", math.sqrt(numero1))

        else:

            print("No existe una raiz real.")

    else:

        print("Opcion incorrecta.")


# ==================================================
# FUNCION 25: CALCULADORA DE DESCUENTOS
# ==================================================

def descuento():

    titulo("CALCULADORA DE DESCUENTOS")

    precio = pedir_decimal("Precio original: ")

    porcentaje = pedir_decimal("Porcentaje de descuento: ")

    if precio is None or porcentaje is None:
        return

    if precio < 0 or porcentaje < 0 or porcentaje > 100:

        print("Datos incorrectos.")
        return

    cantidad = precio * porcentaje / 100

    resultado = precio - cantidad

    print("Precio original:", moneda(precio))

    print("Descuento:", moneda(cantidad))

    print("Precio final:", moneda(resultado))


# ==================================================
# FUNCION 26: CALCULADORA DE IMPUESTOS
# ==================================================

def impuestos():

    titulo("CALCULADORA DE IMPUESTOS")

    precio = pedir_decimal("Precio: ")

    porcentaje = pedir_decimal("Porcentaje de impuesto: ")

    if precio is None or porcentaje is None:
        return

    if precio < 0 or porcentaje < 0:

        print("Datos incorrectos.")
        return

    impuesto = precio * porcentaje / 100

    total = precio + impuesto

    print("Precio original:", moneda(precio))

    print("Impuesto:", moneda(impuesto))

    print("Total:", moneda(total))


# ==================================================
# FUNCION 27: CONVERTIDOR DE MONEDAS
# ==================================================

def convertir_monedas():

    titulo("CONVERTIDOR DE MONEDAS")

    print("1. Pesos a dolares")
    print("2. Pesos a euros")
    print("3. Dolares a pesos")
    print("4. Euros a pesos")

    opcion = input("Selecciona: ")

    cantidad = pedir_decimal("Cantidad: ")

    if cantidad is None or cantidad < 0:
        return

    # Tasas ilustrativas, no son tasas en tiempo real.

    dolar = 4000
    euro = 4400

    if opcion == "1":

        print("Resultado:", cantidad / dolar, "USD")

    elif opcion == "2":

        print("Resultado:", cantidad / euro, "EUR")

    elif opcion == "3":

        print("Resultado:", moneda(cantidad * dolar))

    elif opcion == "4":

        print("Resultado:", moneda(cantidad * euro))

    else:

        print("Opcion incorrecta.")


# ==================================================
# FUNCION 28: CALCULADORA DE EDAD
# ==================================================

def edad():

    titulo("CALCULADORA DE EDAD")

    nacimiento = pedir_entero("Año de nacimiento: ")

    if nacimiento is None:
        return

    actual = datetime.datetime.now().year

    if nacimiento > actual or nacimiento < 1900:

        print("Año incorrecto.")
        return

    resultado = actual - nacimiento

    print("Tu edad aproximada es:", resultado)


# ==================================================
# FUNCION 29: CALCULADORA DE PROMEDIOS
# ==================================================

def promedio():

    titulo("CALCULADORA DE PROMEDIOS")

    numeros = []

    while True:

        dato = input("Introduce un numero o FIN: ")

        if dato.upper() == "FIN":
            break

        try:

            numeros.append(float(dato))

        except ValueError:

            print("Numero incorrecto.")

    if len(numeros) == 0:

        print("No introdujiste numeros.")
        return

    print("Lista:", numeros)

    print("Suma:", sum(numeros))

    print("Promedio:", statistics.mean(numeros))

    print("Mediana:", statistics.median(numeros))

    print("Mayor:", max(numeros))

    print("Menor:", min(numeros))


# ==================================================
# FUNCION 30: CONVERTIDOR DE TEMPERATURA
# ==================================================

def temperatura():

    titulo("CONVERTIDOR DE TEMPERATURA")

    celsius = pedir_decimal("Grados Celsius: ")

    if celsius is None:
        return

    fahrenheit = (celsius * 9 / 5) + 32

    kelvin = celsius + 273.15

    print("Celsius:", celsius)

    print("Fahrenheit:", fahrenheit)

    print("Kelvin:", kelvin)


# ==================================================
# FUNCION 31: CONVERTIDOR DE DISTANCIAS
# ==================================================

def distancias():

    titulo("CONVERTIDOR DE DISTANCIAS")

    metros = pedir_decimal("Cantidad de metros: ")

    if metros is None:
        return

    print("Kilometros:", metros / 1000)

    print("Centimetros:", metros * 100)

    print("Milimetros:", metros * 1000)

    print("Pulgadas:", metros * 39.3701)

    print("Pies:", metros * 3.28084)


# ==================================================
# FUNCION 32: GENERADOR DE NUMEROS
# ==================================================

def generador():

    titulo("GENERADOR DE NUMEROS ALEATORIOS")

    minimo = pedir_entero("Numero minimo: ")

    maximo = pedir_entero("Numero maximo: ")

    if minimo is None or maximo is None:
        return

    if minimo > maximo:

        print("El minimo no puede ser mayor.")
        return

    resultado = random.randint(minimo, maximo)

    print("Numero generado:", resultado)


# ==================================================
# FUNCION 33: JUEGO DE ADIVINAR
# ==================================================

def adivinar():

    titulo("JUEGO DE ADIVINAR")

    numero = random.randint(1, 100)

    intentos = 0

    print("Adivina el numero entre 1 y 100.")

    while True:

        respuesta = pedir_entero("Tu respuesta: ")

        if respuesta is None:
            continue

        intentos += 1

        if respuesta < numero:

            print("El numero secreto es mayor.")

        elif respuesta > numero:

            print("El numero secreto es menor.")

        else:

            print("FELICIDADES, GANASTE.")

            print("Intentos realizados:", intentos)

            break


# ==================================================
# FUNCION 34: PIEDRA PAPEL O TIJERA
# ==================================================

def piedra_papel_tijera():

    titulo("PIEDRA PAPEL O TIJERA")

    opciones = ["piedra", "papel", "tijera"]

    usuario = input("Elige piedra, papel o tijera: ").lower()

    maquina = random.choice(opciones)

    print("La maquina eligio:", maquina)

    if usuario not in opciones:

        print("Opcion incorrecta.")
        return

    if usuario == maquina:

        print("Empate.")

    elif (

        usuario == "piedra" and maquina == "tijera"

        or usuario == "papel" and maquina == "piedra"

        or usuario == "tijera" and maquina == "papel"

    ):

        print("GANASTE.")

    else:

        print("PERDISTE.")


# ==================================================
# FUNCION 35: LANZAR DADO
# ==================================================

def lanzar_dado():

    titulo("LANZAMIENTO DE DADO")

    resultado = random.randint(1, 6)

    print("Lanzando dado...")

    time.sleep(1)

    print("Resultado:", resultado)


# ==================================================
# FUNCION 36: LANZAR MONEDA
# ==================================================

def lanzar_moneda():

    titulo("LANZAMIENTO DE MONEDA")

    resultado = random.choice(["CARA", "SELLO"])

    print("Lanzando moneda...")

    time.sleep(1)

    print("Resultado:", resultado)


# ==================================================
# FUNCION 37: GENERADOR DE CONTRASEÑAS
# ==================================================

def generar_contrasena():

    titulo("GENERADOR DE CONTRASEÑAS")

    longitud = pedir_entero("Longitud de contraseña: ")

    if longitud is None or longitud < 1:
        return

    caracteres = (
        string.ascii_letters
        + string.digits
        + "!@#$%&*"
    )

    contrasena = ""

    for i in range(longitud):

        contrasena += random.choice(caracteres)

    print("Contraseña generada:", contrasena)


# ==================================================
# FIN DE LA PARTE 3
# ==================================================


# ==================================================
# FUNCION 38: MOSTRAR RELOJ
# ==================================================

def reloj():

    titulo("RELOJ DEL SISTEMA")

    ahora = datetime.datetime.now()

    print("Hora:", ahora.strftime("%H:%M:%S"))

    print("Fecha:", ahora.strftime("%d/%m/%Y"))

    print("Dia:", ahora.strftime("%A"))


# ==================================================
# FUNCION 39: MOSTRAR CALENDARIO
# ==================================================

def calendario():

    titulo("CALENDARIO")

    fecha = datetime.datetime.now()

    print("Año:", fecha.year)

    print("Mes:", fecha.month)

    print("Dia:", fecha.day)

    print("Fecha completa:", fecha.strftime("%d/%m/%Y"))


# ==================================================
# FUNCION 40: COMPROBAR NUMERO PRIMO
# ==================================================

def primo():

    titulo("COMPROBADOR DE NUMEROS PRIMOS")

    numero = pedir_entero("Introduce un numero: ")

    if numero is None:
        return

    if numero < 2:

        print("No es primo.")
        return

    es_primo = True

    for i in range(2, math.isqrt(numero) + 1):

        if numero % i == 0:

            es_primo = False

            break

    if es_primo:

        print("El numero es primo.")

    else:

        print("El numero no es primo.")


# ==================================================
# FUNCION 41: TABLA DE MULTIPLICAR
# ==================================================

def tabla():

    titulo("TABLA DE MULTIPLICAR")

    numero = pedir_entero("Introduce un numero: ")

    if numero is None:
        return

    for i in range(1, 13):

        resultado = numero * i

        print(numero, "x", i, "=", resultado)


# ==================================================
# FUNCION 42: CALCULAR FACTORIAL
# ==================================================

def factorial():

    titulo("CALCULADORA DE FACTORIAL")

    numero = pedir_entero("Introduce un numero: ")

    if numero is None:
        return

    if numero < 0:

        print("No existen factoriales negativos.")
        return

    resultado = 1

    for i in range(1, numero + 1):

        resultado *= i

    print("Factorial:", resultado)


# ==================================================
# FUNCION 43: CONVERTIR A BINARIO
# ==================================================

def binario():

    titulo("CONVERSOR BINARIO")

    numero = pedir_entero("Introduce un numero: ")

    if numero is None:
        return

    print("Numero original:", numero)

    print("Binario:", bin(numero))


# ==================================================
# FUNCION 44: CONVERTIR A HEXADECIMAL
# ==================================================

def hexadecimal():

    titulo("CONVERSOR HEXADECIMAL")

    numero = pedir_entero("Introduce un numero: ")

    if numero is None:
        return

    print("Numero original:", numero)

    print("Hexadecimal:", hex(numero))


# ==================================================
# FUNCION 45: CONTADOR DE PALABRAS
# ==================================================

def contador_palabras():

    titulo("CONTADOR DE PALABRAS")

    texto = input("Escribe una frase: ")

    palabras = texto.split()

    letras = sum(1 for caracter in texto if caracter.isalpha())

    espacios = texto.count(" ")

    print("Texto:", texto)

    print("Cantidad de palabras:", len(palabras))

    print("Cantidad de caracteres:", len(texto))

    print("Cantidad de letras:", letras)

    print("Cantidad de espacios:", espacios)


# ==================================================
# FUNCION 46: INVERTIR TEXTO
# ==================================================

def invertir_texto():

    titulo("INVERTIR TEXTO")

    texto = input("Escribe algo: ")

    invertido = texto[::-1]

    print("Texto original:", texto)

    print("Texto invertido:", invertido)


# ==================================================
# FUNCION 47: COMPROBAR PALINDROMO
# ==================================================

def palindromo():

    titulo("COMPROBADOR DE PALINDROMOS")

    texto = input("Introduce una palabra o frase: ")

    texto = texto.lower()

    limpio = ""

    for letra in texto:

        if letra.isalnum():

            limpio += letra

    if limpio == limpio[::-1]:

        print("Es un palindromo.")

    else:

        print("No es un palindromo.")


# ==================================================
# FUNCION 48: GENERAR LISTA ALEATORIA
# ==================================================

def lista_aleatoria():

    titulo("GENERADOR DE LISTAS")

    cantidad = pedir_entero("Cantidad de numeros: ")

    if cantidad is None or cantidad < 1:
        return

    numeros = []

    for i in range(cantidad):

        numero = random.randint(1, 100)

        numeros.append(numero)

    print("Lista generada:")

    print(numeros)

    print("Suma:", sum(numeros))

    print("Promedio:", sum(numeros) / len(numeros))

    print("Mayor:", max(numeros))

    print("Menor:", min(numeros))


# ==================================================
# FUNCION 49: ORDENAR NUMEROS
# ==================================================

def ordenar_numeros():

    titulo("ORDENAR NUMEROS")

    numeros = []

    while True:

        entrada = input("Numero o FIN: ")

        if entrada.upper() == "FIN":

            break

        try:

            numeros.append(float(entrada))

        except ValueError:

            print("Introduce un numero valido.")

    if not numeros:

        print("No hay numeros.")
        return

    print("Lista original:", numeros)

    print("Ascendente:", sorted(numeros))

    print("Descendente:", sorted(numeros, reverse=True))


# ==================================================
# FUNCION 50: BUSCAR NUMERO
# ==================================================

def buscar_numero():

    titulo("BUSCADOR DE NUMEROS")

    numeros = []

    for i in range(20):

        numeros.append(random.randint(1, 100))

    print("Lista:", numeros)

    numero = pedir_entero("Numero que deseas buscar: ")

    if numero is None:
        return

    if numero in numeros:

        print("Numero encontrado.")

        print("Posicion:", numeros.index(numero))

        print("Apariciones:", numeros.count(numero))

    else:

        print("Numero no encontrado.")


# ==================================================
# FUNCION 51: INFORMACION DE LA TIENDA
# ==================================================

def informacion():

    titulo("INFORMACION DEL SUPERMERCADO")

    print("Nombre:", nombre_tienda)

    print("Propietario:", propietario)

    print("Version: 2.0")

    print("Lenguaje: Python")

    print("Tipo: Sistema comercial")

    print("Estado: ACTIVO")

    print("Productos:", len(inventario))

    print("Clientes:", len(clientes))

    print("Empleados:", len(empleados))


# ==================================================
# FUNCION 52: MOSTRAR HISTORIAL GENERAL
# ==================================================

def mostrar_historial():

    titulo("HISTORIAL GENERAL")

    if not historial:

        print("No existen registros.")
        return

    for registro in historial:

        print("--------------------------------")

        print("Fecha:", registro["fecha"])

        print("Actividad:", registro["mensaje"])


# ==================================================
# FUNCION 53: VALOR TOTAL DEL INVENTARIO
# ==================================================

def valor_inventario():

    titulo("VALOR DEL INVENTARIO")

    total = 0

    for producto, datos in inventario.items():

        valor = datos["precio"] * datos["cantidad"]

        total += valor

        print(producto, ":", moneda(valor))

    print("--------------------------------")

    print("VALOR TOTAL:", moneda(total))


# ==================================================
# FUNCION 54: PRODUCTO MAS CARO
# ==================================================

def producto_mas_caro():

    titulo("PRODUCTO MAS CARO")

    if not inventario:

        print("Inventario vacio.")
        return

    producto = max(

        inventario,

        key=lambda nombre: inventario[nombre]["precio"]

    )

    print("Producto:", producto)

    print("Precio:", moneda(inventario[producto]["precio"]))


# ==================================================
# FUNCION 55: PRODUCTO MAS BARATO
# ==================================================

def producto_mas_barato():

    titulo("PRODUCTO MAS BARATO")

    if not inventario:

        print("Inventario vacio.")
        return

    producto = min(

        inventario,

        key=lambda nombre: inventario[nombre]["precio"]

    )

    print("Producto:", producto)

    print("Precio:", moneda(inventario[producto]["precio"]))


# ==================================================
# FIN DE LA PARTE 4
# ==================================================


# ==================================================
# FUNCION 56: EXPORTAR DATOS
# ==================================================

def exportar_datos():

    titulo("GUARDAR INFORMACION")

    datos = {

        "inventario": inventario,

        "clientes": clientes,

        "empleados": empleados,

        "ventas": ventas,

        "proveedores": proveedores,

        "gastos_registrados": gastos_registrados,

        "historial": historial,

        "dinero": dinero,

        "ganancias": ganancias,

        "gastos": gastos,

        "total_ventas": total_ventas,

        "clientes_atendidos": clientes_atendidos,

        "productos_vendidos": productos_vendidos

    }

    try:

        with open(
            "datos_supermercado.json",
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

        print("Datos guardados correctamente.")

    except OSError:

        print("Error al guardar los datos.")


# ==================================================
# FUNCION 57: IMPORTAR DATOS
# ==================================================

def importar_datos():

    global inventario
    global clientes
    global empleados
    global ventas
    global proveedores
    global gastos_registrados
    global historial
    global dinero
    global ganancias
    global gastos
    global total_ventas
    global clientes_atendidos
    global productos_vendidos

    titulo("CARGAR INFORMACION")

    try:

        with open(
            "datos_supermercado.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            datos = json.load(archivo)

        if not isinstance(datos, dict):
            print("Archivo incorrecto.")
            return

        if not confirmar():
            print("Carga cancelada.")
            return

        inventario = datos.get("inventario", {})
        clientes = datos.get("clientes", [])
        empleados = datos.get("empleados", [])
        ventas = datos.get("ventas", [])
        proveedores = datos.get("proveedores", [])

        gastos_registrados = datos.get(
            "gastos_registrados", []
        )

        historial = datos.get("historial", [])

        dinero = datos.get("dinero", 5000000)
        ganancias = datos.get("ganancias", 0)
        gastos = datos.get("gastos", 0)

        total_ventas = datos.get("total_ventas", 0)

        clientes_atendidos = datos.get(
            "clientes_atendidos", 0
        )

        productos_vendidos = datos.get(
            "productos_vendidos", 0
        )

        print("Informacion cargada correctamente.")

    except FileNotFoundError:

        print("No existe ningun archivo guardado.")

    except (OSError, json.JSONDecodeError):

        print("Error leyendo el archivo.")


# ==================================================
# FUNCION 58: SALIR DEL PROGRAMA
# ==================================================

def salir():

    titulo("CERRANDO SUPERMERCADO")

    print("Gracias por utilizar nuestro sistema.")

    print("Nombre:", nombre_tienda)

    print("Ventas realizadas:", len(ventas))

    print("Ganancias:", moneda(ganancias))

    print("Gastos:", moneda(gastos))

    print("Hasta pronto.")

    time.sleep(1)


# ==================================================
# MENU PRINCIPAL
# ==================================================

def menu():

    titulo("MENU PRINCIPAL")

    opciones = {

        1: "Mostrar inventario",
        2: "Registrar producto",
        3: "Eliminar producto",
        4: "Modificar precio",
        5: "Agregar existencias",
        6: "Buscar producto",
        7: "Productos agotados",
        8: "Productos con poco inventario",
        9: "Realizar venta",
        10: "Historial de ventas",
        11: "Registrar cliente",
        12: "Mostrar clientes",
        13: "Buscar cliente",
        14: "Eliminar cliente",
        15: "Registrar empleado",
        16: "Mostrar empleados",
        17: "Eliminar empleado",
        18: "Calcular nomina",
        19: "Registrar proveedor",
        20: "Mostrar proveedores",
        21: "Registrar gasto",
        22: "Mostrar gastos",
        23: "Estadisticas generales",
        24: "Calculadora",
        25: "Calcular descuentos",
        26: "Calcular impuestos",
        27: "Convertir monedas",
        28: "Calcular edad",
        29: "Calcular promedio",
        30: "Convertir temperatura",
        31: "Convertir distancias",
        32: "Generar numero aleatorio",
        33: "Juego de adivinar",
        34: "Piedra papel o tijera",
        35: "Lanzar dado",
        36: "Lanzar moneda",
        37: "Generar contrasena",
        38: "Mostrar reloj",
        39: "Mostrar calendario",
        40: "Comprobar numero primo",
        41: "Tabla de multiplicar",
        42: "Calcular factorial",
        43: "Convertir a binario",
        44: "Convertir a hexadecimal",
        45: "Contador de palabras",
        46: "Invertir texto",
        47: "Comprobar palindromo",
        48: "Generar lista aleatoria",
        49: "Ordenar numeros",
        50: "Buscar numero",
        51: "Informacion de la tienda",
        52: "Mostrar historial general",
        53: "Valor del inventario",
        54: "Producto mas caro",
        55: "Producto mas barato",
        56: "Guardar informacion",
        57: "Cargar informacion",
        58: "Salir del programa"

    }

    for numero, descripcion in opciones.items():

        print(str(numero) + ". " + descripcion)


# ==================================================
# DICCIONARIO DE FUNCIONES
# ==================================================

funciones = {

    1: mostrar_inventario,
    2: registrar_producto,
    3: eliminar_producto,
    4: modificar_precio,
    5: agregar_existencias,
    6: buscar_producto,
    7: productos_agotados,
    8: poco_inventario,
    9: realizar_venta,
    10: historial_ventas,
    11: registrar_cliente,
    12: mostrar_clientes,
    13: buscar_cliente,
    14: eliminar_cliente,
    15: registrar_empleado,
    16: mostrar_empleados,
    17: eliminar_empleado,
    18: calcular_nomina,
    19: registrar_proveedor,
    20: mostrar_proveedores,
    21: registrar_gasto,
    22: mostrar_gastos,
    23: estadisticas,
    24: calculadora,
    25: descuento,
    26: impuestos,
    27: convertir_monedas,
    28: edad,
    29: promedio,
    30: temperatura,
    31: distancias,
    32: generador,
    33: adivinar,
    34: piedra_papel_tijera,
    35: lanzar_dado,
    36: lanzar_moneda,
    37: generar_contrasena,
    38: reloj,
    39: calendario,
    40: primo,
    41: tabla,
    42: factorial,
    43: binario,
    44: hexadecimal,
    45: contador_palabras,
    46: invertir_texto,
    47: palindromo,
    48: lista_aleatoria,
    49: ordenar_numeros,
    50: buscar_numero,
    51: informacion,
    52: mostrar_historial,
    53: valor_inventario,
    54: producto_mas_caro,
    55: producto_mas_barato,
    56: exportar_datos,
    57: importar_datos

}


# ==================================================
# BUCLE PRINCIPAL DEL PROGRAMA
# ==================================================

while True:

    menu()

    opcion = pedir_entero(
        "\nSelecciona una opcion: "
    )

    if opcion == 58:

        salir()

        break

    elif opcion in funciones:

        try:

            funciones[opcion]()

        except Exception as error:

            print("Ocurrio un error:", error)

    else:

        print("Opcion incorrecta.")

    pausa()


# ==================================================
# FIN DEL SUPER SISTEMA PYTHON
# ==================================================

print("PROGRAMA FINALIZADO.")
