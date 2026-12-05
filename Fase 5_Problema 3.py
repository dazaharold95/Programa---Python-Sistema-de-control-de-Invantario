# Nombre del estudiante: Harold Ernesto Daza Ramírez
# Grupo: 213022_414
# Programa: Ingenieria de sistemas
# Problema 3: Sistema de Control de Inventario

# Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Matriz: [codigo, nombre, stock_actual, stock_minimo]
inventario = []

print("==============================================")
print("       SISTEMA DE CONTROL DE INVENTARIO")
print("==============================================")

# Solicitar los datos de cinco articulos
for i in range(5):
    print("\nArticulo", i + 1)

 
# Codigo consecutivo asignado automaticamente
    codigo= "ART-" + str(i + 1).zfill(3)
    print("codigo asignado automaticamente", codigo)

    nombre = input("Ingrese el nombre del articulo: ")


# Validar el stock actual
    while True:
        stock_actual_texto = input("Ingrese el stock actual: ")
        if stock_actual_texto.isdigit():
            stock_actual = int(stock_actual_texto)
            break
        
        print("Error: ingrese un numero entero mayor o igual a cero. ")


# Validar el stock minimo
    while True:
        stock_minimo_texto = input("Ingrese el stock minimo requerido: ")
        if stock_minimo_texto.isdigit():
            stock_minimo = int(stock_minimo_texto)
            break
        print("Error: ingrese un numero entero mayor o igual a cero. ")


# Guardar los datos en la matriz
    inventario.append([codigo, nombre, stock_actual, stock_minimo])


# Mostrar informe de reabastecimiento
print("\n==============================================================")
print("                 INFORME DE REABASTECIMIENTO")
print("==============================================================")
print("{:<10} {:<18} {:>12} {:>16}".format(
     "CODIGO", "ARTICULO", "STOCK ACTUAL", "CANTIDAD A PEDIR"
))
print("--------------------------------------------------------------")

# Recorrer la matriz y calcular cantidades
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("{:<10} {:<18} {:>12} {:>16}".format(
         codigo, nombre, stock_actual, cantidad_pedir
    ))

print("--------------------------------------------------------------")
print("proceso finalizado correctamente. ")