class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        """Presta el libro si está disponible."""
        if self.disponible:
            self.disponible = False
            return True
        return False

    def devolver(self):
        """Devuelve el libro si no está disponible."""
        if not self.disponible:
            self.disponible = True
            return True
        return False

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - [{estado}]"

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanoMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanoMB = tamanoMB

    def prestar(self):
        """Sobrescrito: Los libros digitales siempre están disponibles."""
        print(f"  (Info) Accediendo a copia digital en formato {self.formato}...")
        return True 

    def __str__(self):
        return super().__str__() + f" [Digital: {self.formato}, {self.tamanoMB}MB]"

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        """Agrega un libro nuevo a la colección."""
        self.libros.append(libro)

    def listar_libros(self):
        """Muestra todos los libros con su disponibilidad."""
        print("\n--- Catálogo de la Biblioteca ---")
        for libro in self.libros:
            print(libro)

    def buscar_por_autor(self, autor):
        """Busca y muestra libros de un autor específico."""
        print(f"\nResultados para el autor '{autor}':")
        encontrados = [l for l in self.libros if l.autor.lower() == autor.lower()]
        if encontrados:
            for l in encontrados: print(f" - {l}")
        else:
            print(" No se encontraron libros de este autor.")

    def prestar_libro(self, titulo):
        """Busca un libro por título y lo presta si está disponible."""
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                if libro.prestar():
                    print(f"Se ha prestado: {libro.titulo}")
                else:
                    print(f"El libro '{libro.titulo}' ya está prestado.")
                return
        print(f"El libro '{titulo}' no existe en la biblioteca.")

biblioteca = Biblioteca()

biblioteca.agregar_libro(Libro("1984", "George Orwell", 1949))
biblioteca.agregar_libro(Libro("Don Quijote", "Miguel de Cervantes", 1605))
biblioteca.agregar_libro(Libro("El Aleph", "Jorge Luis Borges", 1949))
biblioteca.agregar_libro(LibroDigital("Cien años de soledad", "Gabriel García Márquez", 1967, "EPUB", 2.5))
biblioteca.agregar_libro(LibroDigital("Ficciones", "Jorge Luis Borges", 1944, "PDF", 1.8))

biblioteca.listar_libros()

print("\nPrueba: Prestar un libro físico")
biblioteca.prestar_libro("1984")

print("\nPrueba: Prestar libro digital 5 veces")
for _ in range(5):
    biblioteca.prestar_libro("Cien años de soledad")

print("\nPrueba: Reintento de préstamo físico")
biblioteca.prestar_libro("1984")

biblioteca.buscar_por_autor("Jorge Luis Borges")

biblioteca.listar_libros()