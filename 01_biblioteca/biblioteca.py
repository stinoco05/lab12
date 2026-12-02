class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self):
        disponibles = []
        for libro in self.libros:
            if libro._disponible == True:
               disponibles.append(libro)
        return disponibles

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        if libro.prestar() == True:
            return False
        return True

 

# --- 3 · Pruebas obligatorias ---
if __name__ == "__main__":
    # a. Crea una Biblioteca y tres objetos Libro diferentes
    mi_biblioteca = Biblioteca()
    libro1 = Libro("Harry Potter y la piedra filosofal", "J. K. Rowling", 1997)
    libro2 = Libro("Drácula", "Bram Stoker", 1897)
    libro3 = Libro("Los juegos del hambre", "Suzanne Collins", 2008)

    # b. Agrega los tres libros al catálogo
    mi_biblioteca.agregar_libro(libro1)
    mi_biblioteca.agregar_libro(libro2)
    mi_biblioteca.agregar_libro(libro3)

    # c. Busca un libro por su título, verifica que fue encontrado y muestra su información
    print("--- Prueba c: Búsqueda exitosa ---")
    libro_encontrado = mi_biblioteca.buscar_por_titulo("Drácula")
    if libro_encontrado is not None:
        print("Libro encontrado:", libro_encontrado.mostrar_info())

    # d. Préstalo, muestra nuevamente la información y comprueba que cambió a «Prestado»
    print("\n--- Prueba d: Primer préstamo ---")
    libro_encontrado.prestar()
    print(libro_encontrado.mostrar_info())

    # e. Intenta prestarlo otra vez: no debe producirse un segundo préstamo
    print("\n--- Prueba e: Intento de segundo préstamo ---")
    resultado_segundo_prestamo = libro_encontrado.prestar()
    print(f"¿Se realizó el segundo préstamo?: {resultado_segundo_prestamo}")
    print(libro_encontrado.mostrar_info())

    # f. Devuélvelo y comprueba que su estado es «Disponible»
    print("\n--- Prueba f: Devolución ---")
    libro_encontrado.devolver()
    print(libro_encontrado.mostrar_info())

    # g. Busca un título inexistente y comprueba que se obtiene None
    print("\n--- Prueba g: Búsqueda de título inexistente ---")
    libro_inexistente = mi_biblioteca.buscar_por_titulo("Orgullo y prejuicio")
    print("Resultado de búsqueda inexistente:", libro_inexistente) 
    