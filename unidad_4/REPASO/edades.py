def validar_edad(edad):
    if not 0 <= edad <= 120:
        raise ValueError("la edad debe estar entre 0 y 120")
    return edad