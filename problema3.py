import re


def contar_caracteres(texto: str) -> int:
    """Devuelve el total de caracteres del texto."""
    return len(texto)


def contar_palabras(texto: str) -> int:
    """Cuenta palabras separadas por espacios y/o puntuación."""
    palabras = re.findall(r"\b\w+\b", texto)
    return len(palabras)


def contar_oraciones(texto: str) -> int:
    """Cuenta oraciones considerando ., ! y ? como delimitadores."""
    # Eliminamos posibles espacios repetidos antes de los delimitadores
    partes = re.split(r"[.!?]+", texto)
    # Filtramos partes vacías
    return sum(1 for p in partes if p.strip())


def palabra_mas_larga(texto: str) -> str | None:
    """Devuelve la palabra más larga en el texto (sin signos de puntuación)."""
    palabras = re.findall(r"\b\w+\b", texto)
    if not palabras:
        return None
    return max(palabras, key=len)


def palabra_mas_corta(texto: str) -> str | None:
    """Devuelve la palabra más corta en el texto (sin signos de puntuación)."""
    palabras = re.findall(r"\b\w+\b", texto)
    if not palabras:
        return None
    return min(palabras, key=len)


def contar_vocales_consonantes(texto: str) -> tuple[int, int]:
    """Devuelve (vocales, consonantes) contando solo letras del alfabeto."""
    vocales = set("aeiouAEIOU")
    letras = [c for c in texto if c.isalpha()]
    contador_vocales = sum(1 for c in letras if c in vocales)
    contador_consonantes = sum(1 for c in letras if c not in vocales)
    return contador_vocales, contador_consonantes


def obtener_texto() -> str:
    """Pide al usuario un texto y valida que no esté vacío."""
    while True:
        texto = input("Ingrese un texto: ").strip()
        if texto:
            return texto
        print("El texto no puede estar vacío. Intente nuevamente.")


def mostrar_estadisticas(texto: str) -> None:
    """Muestra todas las estadísticas calculadas del texto."""
    total_caracteres = contar_caracteres(texto)
    total_palabras = contar_palabras(texto)
    total_oraciones = contar_oraciones(texto)
    mas_larga = palabra_mas_larga(texto)
    mas_corta = palabra_mas_corta(texto)
    vocales, consonantes = contar_vocales_consonantes(texto)

    print("\nEstadísticas del texto:")
    print("------------------------------")
    print(f"Total de caracteres: {total_caracteres}")
    print(f"Total de palabras: {total_palabras}")
    print(f"Total de oraciones: {total_oraciones}")
    print(f"Palabra más larga: {mas_larga if mas_larga is not None else '(ninguna)'}")
    print(f"Palabra más corta: {mas_corta if mas_corta is not None else '(ninguna)'}")
    print(f"Número de vocales: {vocales}")
    print(f"Número de consonantes: {consonantes}\n")


def main() -> None:
    texto = obtener_texto()
    mostrar_estadisticas(texto)


if __name__ == "__main__":
    main()
