from modl.almn import Alumno
from modl.libr import Libro
from serv.gestprest import GestorPrestamos

# Crear alumno
alumno = Alumno("Ami Camila Nava Gtz")

# Crear libro
libro = Libro("Stone Butch Blues", "Leslie Feinberg", "12345")

# Crear gestor
gestor = GestorPrestamos()

# Realizar préstamo
resultado = gestor.realizar_prestamo(libro, alumno)

print(resultado)

# Listar préstamos
gestor.realizar_prestamo(libro, alumno)

