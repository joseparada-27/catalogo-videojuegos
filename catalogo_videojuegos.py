"""Cuenta videojuegos que cumplen criterios de calificación y actualidad."""


def leer_entero(mensaje):
    """Solicita un número entero y repite la pregunta si el dato no es válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada no válida. Escriba un número entero.")


def leer_calificacion(mensaje):
    """Solicita una calificación numérica entre 1 y 10."""
    while True:
        try:
            calificacion = float(input(mensaje))
            if 1 <= calificacion <= 10:
                return calificacion
            print("La calificación debe estar entre 1 y 10.")
        except ValueError:
            print("Entrada no válida. Escriba un número, por ejemplo 8.5.")


def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    """Cuenta títulos que alcanzan ambos criterios de selección.

    Cada registro del catálogo tiene el formato:
    [título, año de lanzamiento, calificación].
    """
    total = 0
    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            total += 1
    return total


def main():
    print("CATÁLOGO DE VIDEOJUEGOS")
    print("Se registrarán al menos 7 títulos.\n")

    umbral_calificacion = leer_calificacion(
        "Ingrese la calificación mínima (de 1 a 10): "
    )
    anio_limite = leer_entero("Ingrese el año límite de lanzamiento: ")
    cantidad = leer_entero("¿Cuántos títulos desea registrar? (mínimo 7): ")
    while cantidad < 7:
        print("Debe registrar al menos 7 títulos.")
        cantidad = leer_entero("¿Cuántos títulos desea registrar?: ")

    catalogo = []
    for posicion in range(cantidad):
        print(f"\nVideojuego {posicion + 1} de {cantidad}")
        nombre = input("Título: ").strip()
        while not nombre:
            print("El título no puede quedar vacío.")
            nombre = input("Título: ").strip()
        anio = leer_entero("Año de lanzamiento: ")
        calificacion = leer_calificacion("Calificación (de 1 a 10): ")
        catalogo.append([nombre, anio, calificacion])

    destacados = contar_titulos_destacados(
        catalogo, umbral_calificacion, anio_limite
    )

    print("\nRESULTADO")
    print(f"Títulos registrados: {len(catalogo)}")
    print(f"Calificación mínima: {umbral_calificacion:g}")
    print(f"Año límite: {anio_limite}")
    print(
        "Videojuegos que cumplen simultáneamente ambos criterios: "
        f"{destacados}"
    )


if __name__ == "__main__":
    main()
