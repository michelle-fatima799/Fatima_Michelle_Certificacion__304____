def mostrar_temperatura(texto):
    try:
        grados = float(texto)
    except ValueError:
        print("temperatura invalidad")
    else:
        print(f"tenperatura: {grados:.1f} °c")
mostrar_temperatura("22.5")
mostrar_temperatura("frio")