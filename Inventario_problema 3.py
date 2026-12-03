# Problema 3: Control y reposicion de inventario
# Autor: Jose Ismael Gomez Gomez

# 1. MATRIZ: [Codigo, Nombre, Stock actual, Stock minimo requerido]
inventario = [
    ["A001", "Pulidora", 3, 10],
    ["A002", "Abrazadera", 15, 10],
    ["A003", "Taladro", 2, 5],
    ["A004", "Serrucho", 8, 8],
    ["A005", "Puntillas x 100", 1, 20]
]

# 2. MODULO: Funcion que determina la cantidad exacta a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# 3. LOGICA DE NEGOCIO Y SALIDA
print("--- REPORTE DE REABASTECIMIENTO ---")
for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    # Salida: nombre y cantidad exacta
    print(f"Articulo: {nombre} | Cantidad a solicitar: {cantidad_pedir}")