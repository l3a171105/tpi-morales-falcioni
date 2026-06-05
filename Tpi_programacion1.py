import csv

paises = []

#funciones del CSV

def cargar_csv(paises):

    try:

        with open("paises.csv", "r", encoding="utf-8") as archivo:

            lector = csv.DictReader(archivo)

            for fila in lector:

                pais = {
                    "nombre": fila["nombre"],
                    "poblacion": int(fila["poblacion"]),
                    "superficie": int(fila["superficie"]),
                    "continente": fila["continente"]
                }

                paises.append(pais)

        print("Archivo CSV cargado correctamente.")

    except FileNotFoundError:
        print("No se encontró el archivo paises.csv.")

    except ValueError:
        print("Error de formato en el archivo CSV.")

    except KeyError:
        print("El CSV no contiene las columnas requeridas.")


def guardar_csv(paises):

    try:

        with open("paises.csv", "w", newline="", encoding="utf-8") as archivo:

            campos = ["nombre", "poblacion", "superficie", "continente"]

            escritor = csv.DictWriter(
                archivo,
                fieldnames=campos
            )

            escritor.writeheader()

            for pais in paises:
                escritor.writerow(pais)

    except Exception as error:
        print(f"Error al guardar el archivo: {error}")

#agregar un país

def agregar_pais(paises):

    while True:
        try:
            nombre = input("Ingrese el nombre del país: ").strip()

            if nombre == "":
                raise ValueError("El campo no puede estar vacío.")

            for pais in paises:
                if pais['nombre'].lower() == nombre.lower():
                    raise ValueError("El país ya se encuentra registrado.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    while True:
        try:
            poblacion = int(input("Ingrese la población: ").strip())

            if poblacion < 0:
                raise ValueError("Introduzca un valor superior o igual a cero.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    while True:
        try:
            superficie = int(input("Ingrese la superficie en km²: ").strip())

            if superficie < 0:
                raise ValueError("Introduzca un valor superior o igual a cero.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    while True:
        try:
            continente = input("Ingrese el continente: ").strip()

            if continente == "":
                raise ValueError("El campo no puede estar vacío.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }

    paises.append(pais)

    guardar_csv(paises)

    print("¡País agregado con éxito!")


#actualizar país

def actualizar_pais(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    while True:
        try:
            buscar = input("Introduzca el país a actualizar: ").strip()

            if buscar == "":
                raise ValueError("El campo no puede estar vacío.")

            encontrado = False

            for pais in paises:

                if pais['nombre'].lower() == buscar.lower():

                    encontrado = True

                    while True:
                        try:
                            poblacion = int(input("Ingrese la nueva población: ").strip())

                            if poblacion < 0:
                                raise ValueError("Introduzca un valor superior o igual a cero.")

                            break

                        except ValueError as error:
                            print(f"Error: {error}")

                    while True:
                        try:
                            superficie = int(input("Ingrese la nueva superficie: ").strip())

                            if superficie < 0:
                                raise ValueError("Introduzca un valor superior o igual a cero.")

                            break

                        except ValueError as error:
                            print(f"Error: {error}")

                    pais['poblacion'] = poblacion
                    pais['superficie'] = superficie

                    guardar_csv(paises)

                    print("¡Datos actualizados con éxito!")
                    return

            if not encontrado:
                print("No se encontró el país.")
                return

        except ValueError as error:
            print(f"Error: {error}")


#buscar país

def buscar_pais(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    while True:
        try:
            buscar = input("Ingrese el nombre del país: ").strip()

            if buscar == "":
                raise ValueError("El campo no puede estar vacío.")

            encontrado = False

            print("\n- RESULTADOS -\n")

            for pais in paises:

                if buscar.lower() in pais['nombre'].lower():

                    encontrado = True

                    print(
                        f"País: {pais['nombre']} | "
                        f"Población: {pais['poblacion']} | "
                        f"Superficie: {pais['superficie']} km² | "
                        f"Continente: {pais['continente']}"
                    )

            if not encontrado:
                print("No se encontraron coincidencias.")

            return

        except ValueError as error:
            print(f"Error: {error}")


#filtrar por continente

def filtrar_continente(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    while True:
        try:
            continente = input("Ingrese el continente: ").strip()

            if continente == "":
                raise ValueError("El campo no puede estar vacío.")

            encontrado = False

            print("\n- RESULTADOS -\n")

            for pais in paises:

                if pais['continente'].lower() == continente.lower():

                    encontrado = True

                    print(
                        f"País: {pais['nombre']} | "
                        f"Población: {pais['poblacion']} | "
                        f"Superficie: {pais['superficie']} km²"
                    )

            if not encontrado:
                print("No se encontraron países para ese continente.")

            return

        except ValueError as error:
            print(f"Error: {error}")


#filtrar por rango de población

def filtrar_poblacion(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    while True:
        try:
            minimo = int(input("Ingrese la población mínima: ").strip())
            maximo = int(input("Ingrese la población máxima: ").strip())

            if minimo < 0 or maximo < 0:
                raise ValueError("Los valores no pueden ser negativos.")

            if minimo > maximo:
                raise ValueError("La población mínima no puede ser mayor que la máxima.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    encontrado = False

    print("\n- RESULTADOS -\n")

    for pais in paises:

        if minimo <= pais['poblacion'] <= maximo:

            encontrado = True

            print(
                f"País: {pais['nombre']} | "
                f"Población: {pais['poblacion']}"
            )

    if not encontrado:
        print("No se encontraron países dentro del rango.")


#filtrar por rango de superficie

def filtrar_superficie(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    while True:
        try:
            minimo = int(input("Ingrese la superficie mínima: ").strip())
            maximo = int(input("Ingrese la superficie máxima: ").strip())

            if minimo < 0 or maximo < 0:
                raise ValueError("Los valores no pueden ser negativos.")

            if minimo > maximo:
                raise ValueError("La superficie mínima no puede ser mayor que la máxima.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    encontrado = False

    print("\n- RESULTADOS -\n")

    for pais in paises:

        if minimo <= pais['superficie'] <= maximo:

            encontrado = True

            print(
                f"País: {pais['nombre']} | "
                f"Superficie: {pais['superficie']} km²"
            )

    if not encontrado:
        print("No se encontraron países dentro del rango.")


#ordenar países

def ordenar_paises(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    while True:
        try:
            print("""
            1. Nombre
            2. Población
            3. Superficie
            """)

            criterio = int(input("Seleccione un criterio: ").strip())

            if criterio not in [1, 2, 3]:
                raise ValueError("Opción fuera de rango.")

            print("""
            1. Ascendente
            2. Descendente
            """)

            orden = int(input("Seleccione un orden: ").strip())

            if orden not in [1, 2]:
                raise ValueError("Opción fuera de rango.")

            break

        except ValueError as error:
            print(f"Error: {error}")

    reverso = orden == 2

    match criterio:

        case 1:
            ordenados = sorted(paises, key=lambda pais: pais['nombre'].lower(), reverse=reverso)

        case 2:
            ordenados = sorted(paises, key=lambda pais: pais['poblacion'], reverse=reverso)

        case 3:
            ordenados = sorted(paises, key=lambda pais: pais['superficie'], reverse=reverso)

    print("\n- LISTADO ORDENADO -\n")

    for pais in ordenados:

        print(
            f"País: {pais['nombre']} | "
            f"Población: {pais['poblacion']} | "
            f"Superficie: {pais['superficie']} km² | "
            f"Continente: {pais['continente']}"
        )


#estadísticas

def estadisticas(paises):

    if not paises:
        print("No se han encontrado países registrados.")
        return

    mayor = paises[0]
    menor = paises[0]

    suma_poblacion = 0
    suma_superficie = 0

    continentes = {}

    for pais in paises:

        if pais['poblacion'] > mayor['poblacion']:
            mayor = pais

        if pais['poblacion'] < menor['poblacion']:
            menor = pais

        suma_poblacion += pais['poblacion']
        suma_superficie += pais['superficie']

        continente = pais['continente']

        if continente in continentes:
            continentes[continente] += 1
        else:
            continentes[continente] = 1

    promedio_poblacion = suma_poblacion / len(paises)
    promedio_superficie = suma_superficie / len(paises)

    print("\n- ESTADÍSTICAS -\n")

    print(f"País con mayor población: {mayor['nombre']} ({mayor['poblacion']})")
    print(f"País con menor población: {menor['nombre']} ({menor['poblacion']})")
    print(f"Promedio de población: {promedio_poblacion:.2f}")
    print(f"Promedio de superficie: {promedio_superficie:.2f}")

    print("\nCantidad de países por continente:\n")

    for continente, cantidad in continentes.items():
        print(f"{continente}: {cantidad}")


#MENÚ PRINCIPAL

cargar_csv(paises)

opcion = 0

while opcion != 9:

    try:
        print("""
        1. Agregar país
        2. Actualizar país
        3. Buscar país
        4. Filtrar por continente
        5. Filtrar por población
        6. Filtrar por superficie
        7. Ordenar países
        8. Estadísticas
        9. Salir
        """)

        opcion = int(input("Seleccione una opción: ").strip())

        match opcion:

            case 1:
                agregar_pais(paises)

            case 2:
                actualizar_pais(paises)

            case 3:
                buscar_pais(paises)

            case 4:
                filtrar_continente(paises)

            case 5:
                filtrar_poblacion(paises)

            case 6:
                filtrar_superficie(paises)

            case 7:
                ordenar_paises(paises)

            case 8:
                estadisticas(paises)

            case 9:
                print("Saliendo del sistema...")

            case _:
                raise ValueError("Opción fuera de rango.")

    except ValueError as error:
        print(f"Error: {error}")