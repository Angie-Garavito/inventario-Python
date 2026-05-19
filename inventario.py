# ------------------------------------------
# PROYECTO: AUDITORÍA DE INVENTARIO 
# ESTUDIANTE: ANGIE GARAVITO CORREDOR
# ------------------------------------------

# MÓDULO / FUNCIÓN:
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Lógica de Negocio:
    - Si Stock Actual < Stock Mínimo -> Cantidad = Mínimo - Actual
    - Si Stock Actual >= Stock Mínimo -> Cantidad = 0
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
        
    return cantidad_pedir


# PROGRAMA PRINCIPAL
def main():
    print("----------------------------------------------------")
    print("         SISTEMA DE AUDITORÍA DE INVENTARIO         ")
    print("----------------------------------------------------\n")
    
    # MATRIZ: Al menos 5 artículos con sus respectivos datos
    # Columnas: [0: Código Artículo, 1: Nombre, 2: Stock Actual, 3: Stock Mínimo]
    inventario = [
        ["A001", "Arroz 1kg", 12, 20],
        ["A002", "Aceite de Cocina", 5, 15],
        ["A003", "Pasta Dental", 30, 10],
        ["A004", "Jabón de Baño", 8, 25],
        ["A005", "Azúcar 1kg", 45, 40]
    ]
    
    print("--- INVENTARIO ACTUAL REGISTRADO ---")
    for articulo in inventario:
        print(f"Cód: {articulo[0]} | Producto: {articulo[1]} | Stock: {articulo[2]} | Mínimo Req: {articulo[3]}")
    
    print("\n--------------------------------------------------")
    print("          LISTA DE PEDIDOS A SOLICITAR              ")
    print("----------------------------------------------------")
    
    # Procesamiento y Salida: Recorrer la matriz llamando a la función
    for i in range(len(inventario)):
        nombre_articulo = inventario[i][1]
        stock_act = inventario[i][2]
        stock_min = inventario[i][3]
        
        # Llamado al módulo
        cantidad_solicitar = calcular_cantidad_a_pedir(stock_act, stock_min)
        
        # Imprimir resultado según requerimiento
        print(f"Artículo: {nombre_articulo:<20} -> Cantidad a pedir: {cantidad_solicitar}")
        
    print("------------------------------------------------------")

# Ejecución del programa
if __name__ == "__main__":
    main()

    
