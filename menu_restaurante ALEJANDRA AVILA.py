# Matriz del menú del restaurante
#ALEJANDRA AVILA
menu_restaurante = [
    ["Hamburguesa", "Comida Rápida", 25000],
    ["Pizza", "Comida Rápida", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Sushi", "Japonesa", 40000],
    ["Tacos", "Mexicana", 22000]
]

categoria_objetivo = "Comida Rápida"
umbral_precio = 20000
descuento = 0.15


def calcular_precio_final(categoria, precio):

    if categoria == categoria_objetivo and precio > umbral_precio:
        precio_final = precio - (precio * descuento)
    else:
        precio_final = precio

    return precio_final


print("===== MENÚ DEL RESTAURANTE =====\n")

for producto in menu_restaurante:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base}")
    print(f"Precio final: ${precio_final}")
    print("-----------------------------")