"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
from biblioteca import Biblioteca, Libro

def test_busqueda_inexistente():
    b= Biblioteca()
    assert b.buscar_por_titulo("x") is ""

def test_busqueda_titulo_existente():
    b= Biblioteca()
    libro = Libro("Drácula", "Bram Stoker", 1897)
    b.agregar_libro(libro)
    assert b.buscar_por_titulo("Drácula") == libro

def test_rechazo_segundo_prestamo():
    b= Biblioteca()
    libro = Libro("Drácula", "Bram Stoker", 1897)
    b.agregar_libro(libro)
    b.prestar_libro("Drácula")
    assert b.prestar_libro("Drácula") is False
    
