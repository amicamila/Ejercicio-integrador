from modl.usr import Usuario

class Bibliotecario(Usuario):
    def __init__(self, nombre, area):
        super().__init__(nombre)
        self._area = area

    def descripcion(self):
        return f"Bibliotecario del área: {self._area}"