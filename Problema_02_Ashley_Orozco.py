# Fundamentos de Programación - Fase 5
# Problema 2. Promoción en el menú de un restaurante
# Estudiante: Ashley Lorena Orozco Fonseca
# Grupo: 213022_1165

CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PROMOCION = 25000
TASA_DESCUENTO = 0.15

# Cada fila contiene el nombre, la categoría y el precio base en pesos.
MENU = [
    ["Pollo a la plancha", "Platos fuertes", 30000],
    ["Pasta con champiñones", "Platos fuertes", 25000],
    ["Arroz con verduras", "Platos fuertes", 22000],
    ["Tabla de entradas", "Entradas", 28000],
    ["Limonada natural", "Bebidas", 8000],
    ["Torta de chocolate", "Postres", 12000],
]


def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final según las condiciones de la promoción."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PROMOCION:
        descuento = precio_base * TASA_DESCUENTO
        return round(precio_base - descuento, 2)

    return precio_base


def mostrar_informe(menu):
    """Recorre la matriz y muestra los precios base y finales."""
    print("INFORME DE PRECIOS DEL RESTAURANTE (COP)")
    print(f"{'Producto':<25} {'Precio base':>14} {'Precio final':>14}")
    print("-" * 55)

    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        base_formateada = f"${precio_base:,.2f}".translate(str.maketrans(",.", ".,"))
        final_formateado = f"${precio_final:,.2f}".translate(str.maketrans(",.", ".,"))
        print(f"{nombre:<25} {base_formateada:>14} {final_formateado:>14}")


if __name__ == "__main__":
    mostrar_informe(MENU)