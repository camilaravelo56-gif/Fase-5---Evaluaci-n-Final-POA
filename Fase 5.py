
# PROBLEMA 2: SISTEMA DE PROMOCIONES DE UN RESTAURANTE

# 1. Definir las condiciones de la promoción
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 10000
DESCUENTO = 0.15

# 2. Crear la matriz de productos
# Formato: [Nombre, Categoria, Precio base]

productos = [
    ["Limonada", "Bebidas", 12000],
    ["Jugo natural", "Bebidas", 8000],
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 35000],
    ["Cafe", "Bebidas", 15000],
    ["Ensalada", "Entradas", 18000],
    ["Malteada", "Bebidas", 20000]
]

# 3. Crear funcion para calcular el precio final

def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# 4. Recorrer la matriz y mostrar los resultados

print("====== MENU DEL RESTAURANTE ======")
print("Categoria con promocion:", CATEGORIA_OBJETIVO)
print("Descuento aplicado: 15%")
print("Umbral de precio: $", UMBRAL_PRECIO)
print("----------------------------------")

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", round(precio_final, 2))
    
    if precio_final < precio_base:
        print("Promocion aplicada: Si")
    else:
        print("Promocion aplicada: No")

    print("----------------------------------")

print("====== FIN DEL PROGRAMA ======")
