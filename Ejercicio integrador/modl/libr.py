class Libro:
    def __init__(self, titulo, autor, isbn):
        self._titulo = titulo
        self._autor = autor
        self._isbn = isbn
        self._disponible = True

    def getTitulo(self):
        return self._titulo

    def getAutor(self):
        return self._autor

    def getISBN(self):
        return self._isbn

    def getDisponibilidad(self):
        return self._disponible

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True