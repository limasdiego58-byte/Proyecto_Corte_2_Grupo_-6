import sqlite3

def conectar():
    return sqlite3.connect("cafeteria_u_sabana.db")


def crear_tablas():
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS proveedores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_empresa TEXT NOT NULL,
            ciudad TEXT NOT NULL,
            nit TEXT NOT NULL UNIQUE
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL,
            tipo TEXT NOT NULL,
            detalle TEXT NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS suministros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            proveedor_id INTEGER NOT NULL,
            producto_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            FOREIGN KEY (proveedor_id) REFERENCES proveedores(id),
            FOREIGN KEY (producto_id) REFERENCES productos(id)
        )
        """)

        conexion.commit()
        conexion.close()
        print("Base de datos y tablas creadas correctamente.")
    except Exception as e:
        print("Error al crear las tablas:", e)


def insertar_proveedor(nombre_empresa, ciudad, nit):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
        INSERT INTO proveedores (nombre_empresa, ciudad, nit)
        VALUES (?, ?, ?)
        """, (nombre_empresa, ciudad, nit))
        conexion.commit()
        conexion.close()
        print("Proveedor insertado correctamente.")
    except Exception as e:
        print("Error al insertar proveedor:", e)


def insertar_producto(nombre, precio, stock, tipo, detalle):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
        INSERT INTO productos (nombre, precio, stock, tipo, detalle)
        VALUES (?, ?, ?, ?, ?)
        """, (nombre, precio, stock, tipo, detalle))
        conexion.commit()
        conexion.close()
        print("Producto insertado correctamente.")
    except Exception as e:
        print("Error al insertar producto:", e)


def insertar_suministro(proveedor_id, producto_id, cantidad, fecha):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
        INSERT INTO suministros (proveedor_id, producto_id, cantidad, fecha)
        VALUES (?, ?, ?, ?)
        """, (proveedor_id, producto_id, cantidad, fecha))
        conexion.commit()
        conexion.close()
        print("Suministro insertado correctamente.")
    except Exception as e:
        print("Error al insertar suministro:", e)


def listar_proveedores():
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM proveedores")
        datos = cursor.fetchall()
        conexion.close()
        return datos
    except Exception as e:
        print("Error al listar proveedores:", e)
        return []


def listar_productos():
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos")
        datos = cursor.fetchall()
        conexion.close()
        return datos
    except Exception as e:
        print("Error al listar productos:", e)
        return []


def actualizar_stock(producto_id, nuevo_stock):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
        UPDATE productos
        SET stock = ?
        WHERE id = ?
        """, (nuevo_stock, producto_id))
        conexion.commit()
        conexion.close()
        print("Stock actualizado correctamente.")
    except Exception as e:
        print("Error al actualizar stock:", e)


def eliminar_suministro(suministro_id):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM suministros WHERE id = ?", (suministro_id,))
        conexion.commit()
        conexion.close()
        print("Suministro eliminado correctamente.")
    except Exception as e:
        print("Error al eliminar suministro:", e)


def mostrar_join_suministros():
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
        SELECT s.id, p.nombre_empresa, pr.nombre, s.cantidad, s.fecha
        FROM suministros s
        JOIN proveedores p ON s.proveedor_id = p.id
        JOIN productos pr ON s.producto_id = pr.id
        """)
        datos = cursor.fetchall()
        conexion.close()
        return datos
    except Exception as e:
        print("Error al hacer JOIN:", e)
        return []