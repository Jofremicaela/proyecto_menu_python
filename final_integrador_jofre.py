##importaciones bd , fecha y colorama:

from conexion_db import DB
db = DB()
import sqlite3
from datetime import datetime
fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

from colorama import Fore, Back, Style, init
init()


""" FUNCIONES DEL MENU : AGREGAR PRODUCTOS
                        VISUALIZAR PRODUCTOS
                        ACTUALIZAR DATOS DE PRODUCTOS
                        ELIMINACION DE PRODUCTO
                        BUSCAR PRODUCTO POR ID O NOMBRE O CATEGORIA
                        REPORTE DE PRODUCTOS BAJOS DE STOCK
    AGREGADO:           IMPRIMIR REPORTE DE PRODUCTOS BAJOS EN STOCK CREANDO UN ARCHIVO TXT "BAJO_STOCK"

                        """

## OPCION 1 : AGREGAR PRODUCTO
def agregar_producto ():
            try:

                nombre = str(input("Nombre del producto: "))
                precio= float(input("Precio del producto: "))
                cantidad= int(input("Cantidad: "))
                descripcion= str(input("Descripcion: "))
                categoria= str(input("Categoria: "))
                fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
            
                if not nombre or not categoria:
                    print(Back.RED + "Error: nombre y categoría no pueden estar vacíos." + Style.RESET_ALL)
                    return
        
                if precio <= 0 or cantidad <= 0:
                    print(Back.RED + "Error: precio y cantidad deben ser mayores a 0." + Style.RESET_ALL)
                    return

                sql = """
                INSERT INTO productos(nombre, precio, cantidad, descripcion, categoria, fecha)
                VALUES (?, ?, ?, ?, ?, ?)
                """

                parametros = (nombre, precio, cantidad, descripcion, categoria, fecha)

                db.ejecutar_consulta(sql, parametros)

                print(Fore.GREEN + "Producto insertado con éxito" + Style.RESET_ALL)
            except ValueError:
                print(Back.RED + "Error: precio o cantidad inválidos. Deben ser números." + Style.RESET_ALL)
            except Exception as e:
                print(Back.RED + f"Error en el ingreso de datos: {e}" + Style.RESET_ALL)
            
            
## OPCION 2: VISUALIZAR PRODUCTOS REGISTRADOS (ver todos)


def mostrar_productos ():
            try:
                with sqlite3.connect("inventariofinal.db") as conn:
                    cursor = conn.cursor()

                cursor.execute("SELECT * FROM productos")
                productos = cursor.fetchall()

                if not productos:
                    print(Fore.RED +"\n No hay productos cargados.\n"+ Style.RESET_ALL)
                else:
                    print("\n LISTA DE PRODUCTOS:\n")
                    for i in productos:
                        print(f"ID:{i[0]} | {i[1]} | Precio:{i[2]} | Cant:{i[3]} | Desc:{i[4]} |Cat:{i[5]} | Fecha:{i[6]}")


            except Exception as e:
                print(Back.RED + f"Error al mostrar datos: {e}" + Style.RESET_ALL)
            


## OPCION 3:  ACTUALIZAR DATOS DE UN PRODUCTO.


def actualizar_productos ():
            try:
                with sqlite3.connect("inventariofinal.db") as conn:
                    cursor = conn.cursor()

                cursor.execute("SELECT * FROM productos")
                productos = cursor.fetchall()

                if not productos:
                    print(Fore.RED +"\n No hay productos cargados.\n"+ Style.RESET_ALL)
                else:
                    print("\n LISTA DE PRODUCTOS:\n")
                    for i in productos:
                        print(f"ID:{i[0]} | {i[1]} | Precio:{i[2]} | Cant:{i[3]} | Desc:{i[4]} |Cat:{i[5]} | Fecha:{i[6]}")



                id_producto = int(input("\nIngrese el id del producto: ")) 

                cursor.execute("SELECT * FROM productos WHERE ID=?", (id_producto,))
                producto = cursor.fetchone()

                if not producto:
                    print(Fore.RED +"\n No existe ese producto en la lista de productos .\n"+ Style.RESET_ALL)
                    
                    return

                print("\nProducto actual:", producto)
                nuevo_nombre = input("Nuevo nombre (enter para no cambiar): ") or producto[1]

                nuevo_precio = input("Nuevo precio (enter para no cambiar): ")
                nuevo_precio = float(nuevo_precio) if nuevo_precio.strip() else producto[2]
        
                nueva_cantidad = input("Nueva cantidad (enter para no cambiar): ")
                nueva_cantidad = int(nueva_cantidad) if nueva_cantidad.strip() else producto[3]
        
                nueva_descripcion = input("Nueva descripción (enter para no cambiar): ") or producto[4]
                nueva_categoria = input("Nueva categoría (enter para no cambiar): ") or producto[5]
        
                nueva_fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # ────────────────────────────────
        # MOSTRAR RESUMEN ANTES DE CONFIRMAR
        
                print("\nNUEVOS DATOS:")
                print(f"Nombre: {nuevo_nombre}")
                print(f"Precio: {nuevo_precio}")
                print(f"Cantidad: {nueva_cantidad}")
                print(f"Descripción: {nueva_descripcion}")
                print(f"Categoría: {nueva_categoria}")
                print(f"Fecha actualización: {nueva_fecha}")

                confirmar = input("\n¿Desea guardar los cambios? (s/n): ").lower()

                if confirmar != "s":
                    
                    print(Fore.RED + "\n Operación cancelada.\n" + Style.RESET_ALL)
                    return
                
                cursor.execute("""
                    UPDATE productos 
                    SET nombre=?, precio=?, cantidad=?, descripcion=?, categoria=?, fecha=?
                    WHERE ID=?""", (nuevo_nombre, nuevo_precio, nueva_cantidad, nueva_descripcion, nueva_categoria, nueva_fecha, id_producto))

                conn.commit()
                print(Fore.GREEN + "\n Producto actualizado correctamente.\n" + Style.RESET_ALL)

            except Exception as e:
                
                print(Back.RED + f"Error al actualizar datos: {e}" + Style.RESET_ALL)
            


## OPCION 4: Eliminación de productos, mediante su ID.

def eliminar_productos ():
            try:
                with sqlite3.connect("inventariofinal.db") as conn:
                    cursor = conn.cursor()
                id_producto_delete = input("Ingrese el id del producto: ")
                if not id_producto_delete:
                        raise ValueError("El ID del producto no puede estar vacío")
                id_producto_borrar = int(id_producto_delete)

                cursor.execute("SELECT * FROM productos WHERE ID=?", (id_producto_borrar,))
                producto = cursor.fetchone()

                if not producto:
                    print(Fore.RED +"\n No existe ese producto en la lista de productos .\n"+ Style.RESET_ALL)
                    return
                print("\nProducto a eliminar:")
                print(f"ID: {producto[0]} | {producto[1]} | Precio: {producto[2]} | Cant: {producto[3]}")

                confirmar = input("\n¿Está seguro que desea eliminarlo? (s/n): ").lower()

                if confirmar != "s":
                        print(Fore.RED + "\nOperación cancelada.\n" + Style.RESET_ALL)
                        return
                cursor.execute("DELETE FROM productos WHERE ID=?", (id_producto_borrar,))
                conn.commit()

                print(Fore.GREEN +"\n Producto Eliminado correctamente.\n"+ Style.RESET_ALL)

            except Exception as e:
                print(Back.RED + f"Error al Borrar producto: {e}" + Style.RESET_ALL)
            




##OPCION 5: Búsqueda de productos, mediante su ID, nombre o categoría.


def buscar_producto ():
            try:
                with sqlite3.connect("inventariofinal.db") as conn:
                    cursor = conn.cursor()   


                id_producto_buscar = input("\n\nIngrese el id del producto: ").strip() 
                nombre_producto_buscar = input("Ingrese el nombre del producto: ").strip()
                categoria_producto_buscar = input("Ingrese la categoria del producto: ").strip()

                query = "SELECT * FROM productos WHERE 1=1"
                params = []

                if id_producto_buscar:
                    id_producto_buscar = int(id_producto_buscar)
                    query += " AND ID = ?"
                    params.append(id_producto_buscar)

                if nombre_producto_buscar:
                    query += " AND nombre = ?"
                    params.append(nombre_producto_buscar)

                if categoria_producto_buscar:
                    query += " AND categoria = ?"
                    params.append(categoria_producto_buscar)

        # Si el usuario no ingresó nada
                if not params:
                    print(Fore.RED + "\nDebe ingresar al menos un criterio de búsqueda.\n" + Style.RESET_ALL)
                    return

                cursor.execute(query, params)
                producto = cursor.fetchone()

        # Mostrar resultados
                if not producto:
                    print(Fore.RED + "\nProducto no encontrado.\n" + Style.RESET_ALL)
                else:
                    print(Fore.GREEN + "\nProducto encontrado:\n" + Style.RESET_ALL)
                    print(f"ID: {producto[0]}")
                    print(f"Nombre: {producto[1]}")
                    print(f"Precio: {producto[2]}")
                    print(f"Cantidad: {producto[3]}")
                    print(f"Descripción: {producto[4]}")
                    print(f"Categoría: {producto[5]}")

            except Exception as e:
                print(Back.RED + f"Error al mostrar datos: {e}" + Style.RESET_ALL)
            




#################################################
##Reporte de productos que tengan una cantidad igual o inferior a un límite especificado por el usuario o usuaria.

def reporte_bajostock ():
            
            try:
                with sqlite3.connect("inventariofinal.db") as conn:
                    cursor = conn.cursor()

                minimo_stock = int(input("Ingrese el stock minimo : "))
                cursor.execute("SELECT * FROM productos WHERE cantidad <= ? ORDER BY cantidad ASC", (minimo_stock,))
                productos = cursor.fetchall()
                
                
                if not productos:
                    print(Fore.RED + "\nNo hay productos con bajo stock" + Style.RESET_ALL)
                    return

                print(Fore.YELLOW +"\nProductos con bajo stock:\n"+ Style.RESET_ALL)

                for prod in productos:
                    print(  f"ID: {prod[0]} |"
                            f"- Nombre: {prod[1]} |"
                            f"- Stock: {prod[3]} unidades")
                    

## se agrego un apcion para IMPRIMIR LISTA DE PRODUCTOS DE STOCK BAJO,generando un archivo descargable txt

                confirmar = input("\n¿Desea imprimir la lista? (s/n): ").lower()

                if confirmar != "s":
                        print(Fore.RED + "\n Operación cancelada. \n" + Style.RESET_ALL)
                        return

                archivo = "bajo_stock.txt"
                fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open(archivo, "w", encoding="utf-8") as f:
                        f.write(f"PRODUCTOS CON BAJO STOCK GENERADO EL: {fecha_actual} \n\n")
                        for prod in productos:
                            f.write(
                                f"ID: {prod[0]} | "
                                f"Nombre: {prod[1]} | "
                                f"Precio: ${prod[2]} | "
                                f"Cantidad: {prod[3]} | "
                                f"Descripción: {prod[4]} | "
                                f"Categoría: {prod[5]}\n")

                print(Fore.GREEN + f"\n Archivo '{archivo}' generado correctamente.\n" + Style.RESET_ALL)
                

            except Exception as e:
                print(Back.RED + f"Error al mostrar datos: {e}" + Style.RESET_ALL)
            






            ################# MENU ###########################
def menu_opciones ():

    while True :
        print ("\n Menu de opciones")
        
        print (" 1. Agregar producto")
        print (" 2. Consultar productos")
        print (" 3. Actualizar Datos")
        print (" 4. Eliminar producto")
        print (" 5. Buscar producto")
        print (" 6. Reporte de stock de productos")
        print (" 7. Salir")

        
        try:
            opcion= input("\n Elige una opcion: ").strip()


            if opcion == "1":
                        
                    agregar_producto()

            elif opcion == "2":

                mostrar_productos ()

            elif opcion == "3":
                
                actualizar_productos ()

            elif opcion == "4":
                    
                    eliminar_productos ()

            elif opcion == "5":
                    
                    buscar_producto ()


            elif opcion == "6":
                    
                    reporte_bajostock ()


            elif opcion == "7":
                    print(Fore.YELLOW + "¡Gracias por usar el programa!"+ Style.RESET_ALL)
                    break
                    
        except:
            print(Back.RED +"Opción no válida. Por favor, ingresá un número del 1 al 7.\n"+ Style.RESET_ALL)

menu_opciones ()
