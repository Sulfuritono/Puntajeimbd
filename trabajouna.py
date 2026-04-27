import os

def cargar_datos(nombre_archivo):
    datos = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            next(archivo)  
            for linea in archivo:
                partes = linea.strip().split(",")

                if len(partes) < 3:
                    continue

                nombre = partes[0].replace("\n", "").strip()

                try:
                    rating = float(partes[1])
                    year = int(partes[2].replace("(", "").replace(")", ""))
                except:
                    continue

                datos.append([nombre, rating, year])

        return datos

    except FileNotFoundError:
        print(" ERROR: No se encontró el archivo CSV")
        print(" Asegúrate de que esté en la misma carpeta")
        return []


def buscar_pelicula(datos, termino):
    resultados = []
    for fila in datos:
        if termino.lower() in fila[0].lower():
            resultados.append(fila)
    return resultados


def estadisticas_rating(datos):
    if len(datos) == 0:
        return None, None, None

    valores = [fila[1] for fila in datos]

    maximo = valores[0]
    minimo = valores[0]
    suma = 0

    for v in valores:
        if v > maximo:
            maximo = v
        if v < minimo:
            minimo = v
        suma += v

    promedio = suma / len(valores)

    return maximo, minimo, promedio


def filtrar_rating(datos, limite):
    resultados = []
    for fila in datos:
        if fila[1] > limite:
            resultados.append(fila)
    return resultados


def mostrar_menu():
    print("\n--- MENÚ ---")
    print("1. Buscar película")
    print("2. Estadísticas de rating")
    print("3. Filtrar por rating")
    print("4. Salir")


def main():
   
    ruta_archivo = os.path.join(os.path.dirname(__file__), "IMDB_Top_250_Movies.csv")

    datos = cargar_datos(ruta_archivo)

    if len(datos) == 0:
        return

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            termino = input("Ingrese nombre de película: ")
            resultados = buscar_pelicula(datos, termino)

            for r in resultados[:10]:
                print(f"{r[0]} | Rating: {r[1]} | Año: {r[2]}")

            print(f"Se encontraron {len(resultados)} resultados")

        elif opcion == "2":
            maximo, minimo, promedio = estadisticas_rating(datos)

            if maximo is None:
                print("No hay datos")
            else:
                print(f"Máximo rating: {maximo}")
                print(f"Mínimo rating: {minimo}")
                print(f"Promedio rating: {promedio:.2f}")

        elif opcion == "3":
            try:
                limite = float(input("Ingrese rating mínimo: "))
            except:
                print("Valor inválido")
                continue

            resultados = filtrar_rating(datos, limite)

            for r in resultados[:10]:
                print(f"{r[0]} | Rating: {r[1]} | Año: {r[2]}")

            print(f"Se encontraron {len(resultados)} resultados")

        elif opcion == "4":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")


main()
