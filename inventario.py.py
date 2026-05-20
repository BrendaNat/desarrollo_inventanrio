#  Inventario de artículos
inventario = [
    ["A01", "Teclado", 2, 5],
    ["A02", "Mouse", 10, 8],
    ["A03", "Monitor", 1, 3],
    ["A04", "Impresora", 0, 2],
    ["A05", "USB", 15, 10]
]

#  Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Generar informe de pedidos
print("Lista de pedidos:")
for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad = calcular_pedido(stock_actual, stock_minimo)
    print(f"- {nombre}: {cantidad} unidades a pedir")
