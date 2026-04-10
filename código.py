# JUSTIFICACIÓN DE LA TÉCNICA USADA
# He utilizado diccionarios y listas para representar el almacén porque son estructuras simples y fáciles de entender.
# Cada estantería es una lista de productos y cada producto es un diccionario.
# Para buscar productos he usado búsqueda lineal, ya que es fácil de emplear.
# He elegido esta técnica porque es sencilla.

import json
with open("productos_almacen_volumen.json", "r", encoding="utf-8") as f:
    almacen = json.load(f)

# 1. AGREGAR PRODUCTO
def agregar_producto(nombre, cantidad, precio, estanteria):
    # Si la estantería no existe, la creamos
    if estanteria not in almacen:
       almacen[estanteria] = []
    # Creamos el producto
    producto = {
     "nombre": nombre,
     "cantidad": cantidad,
     "precio": precio }
    # Añadimos el producto
    almacen[estanteria].append(producto)
    print("Producto agregado correctamente")


# 2. RETIRAR PRODUCTO
def retirar_producto(nombre, cantidad):
    for estanteria in almacen:
         for producto in almacen[estanteria]:
             if producto["nombre"] == nombre:
                 if producto["cantidad"] >= cantidad:
                     producto["cantidad"] -= cantidad
                     print("Producto retirado correctamente")
                     return
                 else:
                     print("Error: no hay suficiente cantidad")
                 return
    print("Producto no encontrado")


# 3. BUSCAR PRODUCTO
def buscar_producto(nombre):
    encontrado = False
    # Búsqueda lineal
    for estanteria in almacen:
        for producto in almacen[estanteria]:
             if producto["nombre"] == nombre:
              print("Producto encontrado:")
              print("Estantería:", estanteria)
              print("Cantidad:", producto["cantidad"])
              encontrado = True
    if not encontrado:
        print("Producto no encontrado")


# 4. ESTADO DEL ALMACÉN
def estado_almacen():
    total_valor = 0
    for estanteria in almacen:
      print("\n", estanteria)
      total_productos = 0
      for producto in almacen[estanteria]:
          print("-", producto["nombre"], "| Cantidad:", producto["cantidad"], "| Precio:", producto["precio"])
          total_productos += producto["cantidad"]
          # calcular valor total
          total_valor += producto["cantidad"] * producto["precio"]
      print("Total productos en esta estantería:", total_productos)
    print("\nValor total del almacén:", round(total_valor, 2))


# 5. TRANSFERIR PRODUCTOS
def transferir_producto(nombre, cantidad, origen, destino):
    if origen not in almacen or destino not in almacen:
     print("Error: estantería no válida")
     return
    # Buscar producto en origen
    for producto in almacen[origen]:
        if producto["nombre"] == nombre:
            if producto["cantidad"] < cantidad:
             print("Error: no hay suficiente cantidad para transferir")
             return
            # Restar del origen
            producto["cantidad"] -= cantidad
            # Buscar si existe en destino
            for prod_dest in almacen[destino]:
                if prod_dest["nombre"] == nombre:
                 prod_dest["cantidad"] += cantidad
                 print("Transferencia realizada correctamente")
                 return
            # Si no existe en destino, se crea
            nuevo = {
             "nombre": nombre,
             "cantidad": cantidad,
             "precio": producto["precio"]}
            almacen[destino].append(nuevo)
            print("Transferencia realizada correctamente")
            return
    print("Producto no encontrado en estantería origen")