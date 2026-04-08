class Producto:
    def __init__(self, nombre, precio, stock):
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    def get_nombre(self):
        return self.__nombre

    def get_precio(self):
        return self.__precio

    def get_stock(self):
        return self.__stock

    def set_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
            return True
        return False

    def set_stock(self, nuevo_stock):
        if nuevo_stock >= 0:
            self.__stock = nuevo_stock
            return True
        return False

    def aumentar_stock(self, cantidad):
        if cantidad > 0:
            self.__stock += cantidad
            return True
        return False

    def reducir_stock(self, cantidad):
        if cantidad > 0 and cantidad <= self.__stock:
            self.__stock -= cantidad
            return True
        return False

    def mostrar_info(self):
        return f"Producto: {self.__nombre} | Precio: {self.__precio} | Stock: {self.__stock}"


class Bebida(Producto):
    def __init__(self, nombre, precio, stock, tamaño):
        super().__init__(nombre, precio, stock)
        self.__tamaño = tamaño

    def get_tamaño(self):
        return self.__tamaño

    def set_tamaño(self, nuevo_tamaño):
        if nuevo_tamaño != "":
            self.__tamaño = nuevo_tamaño
            return True
        return False

    def mostrar_info(self):
        return f"Bebida: {self.get_nombre()} | Precio: {self.get_precio()} | Stock: {self.get_stock()} | Tamaño: {self.__tamaño}"


class Snack(Producto):
    def __init__(self, nombre, precio, stock, gramos):
        super().__init__(nombre, precio, stock)
        self.__gramos = gramos

    def get_gramos(self):
        return self.__gramos

    def set_gramos(self, nuevos_gramos):
        if nuevos_gramos > 0:
            self.__gramos = nuevos_gramos
            return True
        return False

    def mostrar_info(self):
        return f"Snack: {self.get_nombre()} | Precio: {self.get_precio()} | Stock: {self.get_stock()} | Gramos: {self.__gramos}"