# Lista principal
estudiantes = []


# ==========================
# VALIDACIONES
# ==========================

def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad):
    return edad > 0


def validar_nota(nota):
    return 1.0 <= nota <= 7.0


# ==========================
# MENÚ
# ==========================

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))

            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opción entre 1 y 6.")

        except ValueError:
            print("Debe ingresar un número válido.")


# ==========================
# FUNCIONES DEL SISTEMA
# ==========================

def agregar_estudiante(lista_estudiantes):

    nombre = input("Ingrese nombre del estudiante: ")

    if not validar_nombre(nombre):
        print("Error: nombre inválido.")
        return

    try:
        edad = int(input("Ingrese edad: "))
    except ValueError:
        print("Error: la edad debe ser un número entero.")
        return

    if not validar_edad(edad):
        print("Error: la edad debe ser mayor que cero.")
        return

    try:
        nota = float(input("Ingrese nota: "))
    except ValueError:
        print("Error: la nota debe ser numérica.")
        return

    if not validar_nota(nota):
        print("Error: la nota debe estar entre 1.0 y 7.0.")
        return

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "aprobado": False
    }

    lista_estudiantes.append(estudiante)

    print("Estudiante agregado correctamente.")


def buscar_estudiante(lista_estudiantes, nombre_buscar):

    for posicion in range(len(lista_estudiantes)):

        if lista_estudiantes[posicion]["nombre"] == nombre_buscar:
            return posicion

    return -1


def eliminar_estudiante(lista_estudiantes):

    nombre = input("Ingrese el nombre del estudiante a eliminar: ")

    posicion = buscar_estudiante(lista_estudiantes, nombre)

    if posicion != -1:
        lista_estudiantes.pop(posicion)
        print("Estudiante eliminado correctamente.")
    else:
        print(f"El estudiante '{nombre}' no se encuentra registrado.")


def actualizar_estados(lista_estudiantes):

    for estudiante in lista_estudiantes:

        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False

    print("Estados actualizados correctamente.")


def mostrar_estudiantes(lista_estudiantes):

    actualizar_estados(lista_estudiantes)

    if len(lista_estudiantes) == 0:
        print("No existen estudiantes registrados.")
        return

    print("\n=== LISTA DE ESTUDIANTES ===")

    for estudiante in lista_estudiantes:

        estado = "REPROBADO"

        if estudiante["aprobado"]:
            estado = "APROBADO"

        print(f"\nNombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado}")
        print("*" * 45)


# ==========================
# PROGRAMA PRINCIPAL
# ==========================

while True:

    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_estudiante(estudiantes)

    elif opcion == 2:

        nombre = input("Ingrese nombre del estudiante a buscar: ")

        posicion = buscar_estudiante(estudiantes, nombre)

        if posicion != -1:

            estudiante = estudiantes[posicion]

            print("\nEstudiante encontrado")
            print(f"Posición: {posicion}")
            print(f"Nombre: {estudiante['nombre']}")
            print(f"Edad: {estudiante['edad']}")
            print(f"Nota: {estudiante['nota']}")

        else:
            print("Estudiante no encontrado.")

    elif opcion == 3:
        eliminar_estudiante(estudiantes)

    elif opcion == 4:
        actualizar_estados(estudiantes)

    elif opcion == 5:
        mostrar_estudiantes(estudiantes)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva pronto.")
        break