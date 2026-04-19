from modl.usr import Usuario

class Alumno(Usuario):
    def __init__(self, nombre):
        super().__init__(nombre)

    def descripcion(self):
        return f"Alumno: {self._nombre}"