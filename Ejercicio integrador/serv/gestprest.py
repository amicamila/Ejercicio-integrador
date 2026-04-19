from modl.libr import Libro
from modl.prst import Prestamo
class GestorPrestamos:
    def __init__(self):
        self.prestamos = []

    def realizar_prestamo(self, libro, usuario):
        if libro.getDisponibilidad():
            libro.prestar()
            prestamo = Prestamo(libro, usuario, "fecha_actual")
            self.prestamos.append(prestamo)
            return "Préstamo realizado correctamente"
        else:
            return "El libro no está disponible"