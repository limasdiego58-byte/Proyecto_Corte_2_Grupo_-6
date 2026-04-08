from producto import Bebida, Snack
from persona import Proveedor
from transaccion import Suministro
from database import (
    crear_tablas,
    insertar_proveedor,
    insertar_producto,
    insertar_suministro,
    listar_proveedores,
    listar_productos,
    actualizar_stock,
    eliminar_suministro,
    mostrar_join_suministros
)

def main():
    print("=== CAFETERÍA U. SABANA ===")
    print("Inicializando sistema...\n")

    crear_tablas()

    bebida1 = Bebida("Coca-Cola", 4500, 20, "400 ml")
    bebida2 = Bebida("Jugo Hit", 3500, 15, "500 ml")
    snack1 = Snack("Papas Margarita", 3000, 10, 150)
    snack2 = Snack("Chocoramo", 2500, 12, 80)
    snack3 = Snack("Galletas Festival", 2000, 18, 60)

    proveedor1 = Proveedor("Distribuidora Andina", "Bogotá", "900123456")
    proveedor2 = Proveedor("Snacks del Norte", "Chía", "800987654")
    proveedor3 = Proveedor("Bebidas Express", "Cajicá", "901555777")
    proveedor4 = Proveedor("Alimentos Sabana", "Bogotá", "901111222")
    proveedor5 = Proveedor("Comercializadora Centro", "Zipaquirá", "901333444")

    print(proveedor1.mostrar_info())
    print(bebida1.mostrar_info())
    print(snack1.mostrar_info())
    print()

    insertar_proveedor(proveedor1.get_nombre(), proveedor1.get_ciudad(), proveedor1.get_nit())
    insertar_proveedor(proveedor2.get_nombre(), proveedor2.get_ciudad(), proveedor2.get_nit())
    insertar_proveedor(proveedor3.get_nombre(), proveedor3.get_ciudad(), proveedor3.get_nit())
    insertar_proveedor(proveedor4.get_nombre(), proveedor4.get_ciudad(), proveedor4.get_nit())
    insertar_proveedor(proveedor5.get_nombre(), proveedor5.get_ciudad(), proveedor5.get_nit())

    insertar_producto(bebida1.get_nombre(), bebida1.get_precio(), bebida1.get_stock(), "Bebida", bebida1.get_tamaño())
    insertar_producto(bebida2.get_nombre(), bebida2.get_precio(), bebida2.get_stock(), "Bebida", bebida2.get_tamaño())
    insertar_producto(snack1.get_nombre(), snack1.get_precio(), snack1.get_stock(), "Snack", snack1.get_gramos())
    insertar_producto(snack2.get_nombre(), snack2.get_precio(), snack2.get_stock(), "Snack", snack2.get_gramos())
    insertar_producto(snack3.get_nombre(), snack3.get_precio(), snack3.get_stock(), "Snack", snack3.get_gramos())

    print("\n=== PROVEEDORES REGISTRADOS ===")
    for proveedor in listar_proveedores():
        print(proveedor)

    print("\n=== PRODUCTOS REGISTRADOS ===")
    for producto in listar_productos():
        print(producto)

    proveedor1.suministrar_producto(bebida1, 10)
    proveedor2.suministrar_producto(snack1, 5)

    actualizar_stock(1, bebida1.get_stock())
    actualizar_stock(3, snack1.get_stock())

    suministro1 = Suministro(1, 1, 10)
    suministro2 = Suministro(2, 3, 5)
    suministro3 = Suministro(3, 2, 8)
    suministro4 = Suministro(4, 4, 6)
    suministro5 = Suministro(5, 5, 7)

    insertar_suministro(suministro1.get_proveedor_id(), suministro1.get_producto_id(), suministro1.get_cantidad(), suministro1.get_fecha())
    insertar_suministro(suministro2.get_proveedor_id(), suministro2.get_producto_id(), suministro2.get_cantidad(), suministro2.get_fecha())
    insertar_suministro(suministro3.get_proveedor_id(), suministro3.get_producto_id(), suministro3.get_cantidad(), suministro3.get_fecha())
    insertar_suministro(suministro4.get_proveedor_id(), suministro4.get_producto_id(), suministro4.get_cantidad(), suministro4.get_fecha())
    insertar_suministro(suministro5.get_proveedor_id(), suministro5.get_producto_id(), suministro5.get_cantidad(), suministro5.get_fecha())

    print("\n=== CONSULTA CON JOIN ===")
    for fila in mostrar_join_suministros():
        print(fila)

    print("\n=== PRUEBA UPDATE ===")
    actualizar_stock(2, 30)

    print("\n=== PRUEBA DELETE ===")
    eliminar_suministro(5)

    print("\n=== JOIN FINAL ===")
    for fila in mostrar_join_suministros():
        print(fila)


if __name__ == "__main__":
    main()