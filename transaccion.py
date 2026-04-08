from datetime import datetime

class Registro:
    def __init__(self, fecha=None):
        if fecha is None:
            self.__fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            self.__fecha = fecha

    def get_fecha(self):
        return self.__fecha

    def set_fecha(self, nueva_fecha):
        if nueva_fecha != "":
            self.__fecha = nueva_fecha
            return True
        return False


class Suministro(Registro):
    def __init__(self, proveedor_id, producto_id, cantidad, fecha=None):
        super().__init__(fecha)
        self.__proveedor_id = proveedor_id
        self.__producto_id = producto_id
        self.__cantidad = cantidad

    def get_proveedor_id(self):
        return self.__proveedor_id

    def get_producto_id(self):
        return self.__producto_id

    def get_cantidad(self):
        return self.__cantidad

    def set_cantidad(self, nueva_cantidad):
        if nueva_cantidad > 0:
            self.__cantidad = nueva_cantidad
            return True
        return False

    def mostrar_info(self):
        return f"Suministro | Proveedor ID: {self.__proveedor_id} | Producto ID: {self.__producto_id} | Cantidad: {self.__cantidad} | Fecha: {self.get_fecha()}"