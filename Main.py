import sqlite3 


def crear_base():

    conexion = sqlite3.connect("database.db")

    cursor = conexion.cursor() 

    cursor.execute("""CREATE TABLE IF NOT EXISTS Producto (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, cantidad INTEGER, precio REAL, categoria TEXT, descripcion TEXT)""")
   

    conexion.commit()

    conexion.close()


def registrar_producto():

    conexion = sqlite3.connect("database.db")
    cursor = conexion.cursor()

    nombre = input("Ingrese el nombre del producto: ")

    cantidad = int(input("cantidad: "))

    precio = float(input("El precio del producto es: "))

    categoria = input("Ingrese la categoria del producto: ")

    descripcion = input("Ingrese la descripcion del producto: ")

    cursor.execute("""INSERT INTO Producto (nombre, cantidad, precio, categoria, descripcion) VALUES (?,?,?,?,?)""", (nombre, cantidad,precio,categoria,descripcion))
    print("El producto se ingreso correctamente...")
    conexion.commit()

    conexion.close()


def actualizar_producto():

    conexion = sqlite3.connect("database.db")

    cursor = conexion.cursor()
    

    id = int(input("Ingrese el ID del producto: "))

    precio_actualizado = float(input("Ingrese el precio actual: "))

    cantidad_actualizada = int(input("Ingrese la cantidad actual:"))

    nombre_actualizado = input("Modifique el nombre: ")

    cursor.execute("""UPDATE Producto SET Nombre=?, Cantidad=?, Precio=? WHERE id = ?""",

    (nombre_actualizado, cantidad_actualizada, precio_actualizado, id))
    

    conexion.commit()

    conexion.close()



def buscar_producto():

    conexion = sqlite3.connect("database.db")

    cursor = conexion.cursor()

    id = int(input("Ingrese el id del producto: "))

    cursor.execute("""SELECT * FROM Producto WHERE id = ?""", (id,))

    resultado = cursor.fetchone()

    print(type(resultado))

    if resultado is None:

        print("El id no existe")

    else:

        print("id:", resultado[0], "nombre", resultado[1],"cantidad",resultado[2],"precio",resultado[3], "categoria", resultado[4], "descripcion",resultado[5])



    conexion.commit()

    conexion.close()
    
# Función para mostrar todos los productos en la base de datos
def mostrar_productos():
    conexion = sqlite3.connect("database.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM Producto")
    productos = cursor.fetchall()
    if not productos:
        print("No hay productos registrados.")
    else:
        print("--- Lista de Productos ---")
        for producto in productos: # Formato de impresión mejorado para mayor claridad
            print(f"ID: {producto[0]}, Nombre: {producto[1]}, Cantidad: {producto[2]}, Precio: {producto[3]}, Categoría: {producto[4]}, Descripción: {producto[5]}")
            print("-------------------------")
    
    conexion.commit()
    conexion.close()
       

def eliminar_producto():#Funcion para eliminar productos

    conexion = sqlite3.connect("database.db")#Conecta con la base de datos

    cursor = conexion.cursor()#Interactua con la base de datos
    

    id = int(input("Ingrese el id del producto: "))


    cursor.execute("""DELETE FROM Producto WHERE id= ?""", (id,))#realiza acciones en la base de datos

    print("El producto ingresado se ha borrado exitosamente...")


    conexion.commit()#Guarda los cambios realizados en la base de datos

    conexion.close()#Cierra la accion



def reporte_bajo_stock():

    conexion = sqlite3.connect("database.db")

    cursor = conexion.cursor()


    cursor.execute( """SELECT * FROM Producto WHERE cantidad < 10""")

    tabla = cursor.fetchall()

    if not tabla:
        print("No hay productos registrados.")
    else:
        print("--- Bajo STOCK de Productos ---")
        for filas in tabla:
            print( f"ID:", filas[0],"nombre", filas[1], "cantidad", filas[2], "precio", filas[3])
            print("-------------------------")

    conexion.commit()

    conexion.close()


def menu():


    print("Menu")

    print("1. Registrar producto")

    print("2. Mostrar Producto")

    print("3. Actualizar Producto")

    print("4. Eliminar Producto")

    print("5. Buscar Producto")

    print("6. Reportes de Bajo Stock")

    print("7. SALIR")

if __name__ == "__main__":
    crear_base()

while True:
    

    menu()


    opcion=int(input("Ingrese una opcion: "))


    if opcion == 1:

        registrar_producto()

    elif opcion == 2:

        mostrar_productos()
    elif opcion == 3:

        actualizar_producto()

    elif opcion == 4:

        eliminar_producto()

    elif opcion == 5:

        buscar_producto()

    elif opcion == 6:

        reporte_bajo_stock()

    elif opcion == 7:

        print("Saliendo del programa")

        break

    else:

        print("La opcion es incorrecta intente de nuevo")

        menu()


