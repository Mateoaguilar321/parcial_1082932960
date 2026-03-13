import re


def tiene_longitud_valida(contraseña: str) -> bool:
    """Verifica que la contraseña tenga entre 8 y 20 caracteres."""
    return 8 <= len(contraseña) <= 20


def tiene_mayuscula(contraseña: str) -> bool:
    """Verifica que la contraseña tenga al menos una letra mayúscula."""
    return any(c.isupper() for c in contraseña)


def tiene_minuscula(contraseña: str) -> bool:
    """Verifica que la contraseña tenga al menos una letra minúscula."""
    return any(c.islower() for c in contraseña)


def tiene_numero(contraseña: str) -> bool:
    """Verifica que la contraseña tenga al menos un dígito."""
    return any(c.isdigit() for c in contraseña)


def tiene_caracter_especial(contraseña: str) -> bool:
    """Verifica que la contraseña tenga al menos un carácter especial permitido."""
    especiales = set("!@#$%^&*")
    return any(c in especiales for c in contraseña)


def validar_contraseña(contraseña: str) -> bool:
    """Valida la contraseña contra todos los criterios.

    Devuelve True si cumple todos los criterios, False en caso contrario.
    """
    return (
        tiene_longitud_valida(contraseña)
        and tiene_mayuscula(contraseña)
        and tiene_minuscula(contraseña)
        and tiene_numero(contraseña)
        and tiene_caracter_especial(contraseña)
    )


def obtener_errores(contraseña: str) -> list[str]:
    """Devuelve una lista de mensajes con los criterios que no se cumplen."""
    errores: list[str] = []

    if not tiene_longitud_valida(contraseña):
        errores.append("- Debe tener entre 8 y 20 caracteres.")

    if not tiene_mayuscula(contraseña):
        errores.append("- Debe tener al menos una letra mayúscula.")

    if not tiene_minuscula(contraseña):
        errores.append("- Debe tener al menos una letra minúscula.")

    if not tiene_numero(contraseña):
        errores.append("- Debe tener al menos un número.")

    if not tiene_caracter_especial(contraseña):
        errores.append("- Debe tener al menos un carácter especial: !@#$%^&*")

    return errores


def main() -> None:
    """Pide contraseñas al usuario hasta que se ingrese una válida."""
    while True:
        contraseña = input("Ingrese una contraseña: ")
        if validar_contraseña(contraseña):
            print("Contraseña válida.")
            break

        print("La contraseña no es válida. Revisa los siguientes puntos:")
        for error in obtener_errores(contraseña):
            print(error)
        print()


if __name__ == "__main__":
    main()
