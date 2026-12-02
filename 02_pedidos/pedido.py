"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto


class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")
        self._productos.append(producto)

    def calcular_total(self):
        return sum(producto.precio for producto in self._productos)

    def mostrar_resumen(self):
        if not self._productos:
            return f"Pedido de {self.cliente}: sin productos (Total: $0.00)"
        nombres = ", ".join(p.mostrar_info() for p in self._productos)
        return f"Pedido de {self.cliente}: {nombres} | Total: ${self.calcular_total():.2f}"