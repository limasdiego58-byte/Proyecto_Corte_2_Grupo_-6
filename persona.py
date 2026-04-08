class Persona:
    def __init__(self, nombre, ciudad):
        self.__nombre = nombre
        self.__ciudad = ciudad

    def get_nombre(self):
        return self.__nombre

    def get_ciudad(self):
        return self.__ciudad

    def set_nombre(self, nuevo_nombre):
        if nuevo_nombre != "":
            self.__nombre = nuevo_nombre
            return True
        return False

    def set_ciudad(self, nueva_ciudad):
        if nueva_ciudad != "":
            self.__ciudad = nueva_ciudad
            return True
        return False


class Proveedor(Persona):
    def __init__(self, nombre_empresa, ciudad, nit):
        super().__init__(nombre_empresa, ciudad)
        self.__nit = nit

    def get_nit(self):
        return self.__nit

    def set_nit(self, nuevo_nit):
        if nuevo_nit != "" and nuevo_nit.isdigit():
            self.__nit = nuevo_nit
            return True
        return False

    def suministrar_producto(self, producto, cantidad):
        if cantidad > 0:
            return producto.aumentar_stock(cantidad)
        return False

    def mostrar_info(self):
        return f"Proveedor: {self.get_nombre()} | Ciudad: {self.get_ciudad()} | NIT: {self.__nit}"