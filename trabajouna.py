import os
import csv

def cargar_datos(nombre_archivo):
    datos = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            next(lector)  # saltar encabezado
            for fila in lector:
                if len(fila) < 3:
                    continue
                nombre = fila[0].strip()
                try:
                    rating = float(fila[1])
                    year_str = fila[2].strip().replace("(", "").replace(")", "")
                    year = int(year_str)
                    datos.append([nombre, rating, year])
                except (ValueError, IndexError):
                    continue
        return datos
    except FileNotFoundError:
        print(" ERROR: No se encontró el archivo CSV")
        return []


def buscar_pelicula(datos, termino):
    return [fila for fila in datos if termino.lower() in fila[0].lower()]


def estadisticas_rating(datos):
    if not datos:
        return None, None, None
    valores = [fila[1] for fila in datos]
    return max(valores), min(valores), sum(valores) / len(valores)


def filtrar_rating(datos, limite):
    return [fila for fila in datos if fila[1] > limite]


def mostrar_menu():
    print("\n--- MENÚ ---")
    print("1. Buscar película")
    print("2. Estadísticas de rating")
    print("3. Filtrar por rating (> límite)")
    print("4. Salir")


def main():
    # === RUTA CORREGIDA (esta es la solución al error que tenías) ===
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ruta_archivo = os.path.join(script_dir, "IMDB_Top_250_Movies.csv")

    print(f"Buscando archivo en: {ruta_archivo}")

    datos = cargar_datos(ruta_archivo)

    if len(datos) == 0:
        print("\nNo se pudieron cargar los datos.")
        print("Verifica que el archivo se llame exactamente:")
        print("   IMDB_Top_250_Movies.csv")
        print("y que esté en la misma carpeta que este script.")
        return

    print(f"Se cargaron {len(datos)} películas correctamente.\n")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            termino = input("Ingrese nombre de película (o parte del nombre): ").strip()
            resultados = buscar_pelicula(datos, termino)

            if not resultados:
                print("No se encontraron películas que coincidan.")
            else:
                for r in resultados[:10]:
                    print(f"{r[0]} | Rating: {r[1]} | Año: {r[2]}")
                print(f"\nSe encontraron {len(resultados)} resultados.")
                if len(resultados) > 10:
                    print(f"... y {len(resultados) - 10} más.")

        elif opcion == "2":
            maximo, minimo, promedio = estadisticas_rating(datos)
            print(f"Máximo rating: {maximo}")
            print(f"Mínimo rating: {minimo}")
            print(f"Promedio rating: {promedio:.2f}")

        elif opcion == "3":
            try:
                limite = float(input("Ingrese rating mínimo: "))
                resultados = filtrar_rating(datos, limite)

                if not resultados:
                    print(f"No se encontraron películas con rating mayor a {limite}")
                else:
                    for r in resultados[:10]:
                        print(f"{r[0]} | Rating: {r[1]} | Año: {r[2]}")
                    print(f"\nSe encontraron {len(resultados)} resultados.")
                    if len(resultados) > 10:
                        print(f"... y {len(resultados) - 10} más.")
            except ValueError:
                print("Valor inválido. Debe ingresar un número.")

        elif opcion == "4":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()