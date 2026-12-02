"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto
from pedido import Pedido


def test_total_dos_productos():
    pedido = Pedido("Ana Gómez")
    p1 = Producto("Monitor", 200.00)
    p2 = Producto("Cable HDMI", 15.50)

    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    assert pedido.calcular_total() == 215.50


def test_pedido_vacio():
    pedido = Pedido("Luis Torres")
    assert pedido.calcular_total() == 0
    assert "sin productos" in pedido.mostrar_resumen()


def test_rechazo_tipo_incorrecto():
    pedido = Pedido("María López")
    try:
        pedido.agregar_producto("Esto no es un producto")
        assert False, "Debió lanzar TypeError"
    except TypeError:
        assert True
