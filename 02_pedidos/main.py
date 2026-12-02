"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto
from pedido import Pedido


if __name__ == "__main__":
    # 1. Crear 2 productos
    prod1 = Producto("agua", 75.50)
    prod2 = Producto("pepsi", 34.50)

    # 2. Crear 1 pedido
    mi_pedido = Pedido("pedido uno")

    # 3. Agregar los productos al pedido
    mi_pedido.agregar_producto(prod1)
    mi_pedido.agregar_producto(prod2)

    # 4. Mostrar el total y el resumen
    print(f"Total del pedido: ${mi_pedido.calcular_total():.2f}\n")
    print(mi_pedido.mostrar_resumen())