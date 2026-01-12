# Servicio del estudiante
# Maneja la lógica del sistema

from escuela_app.modelos.estudiante import Estudiante

class EstudianteService:

    def crear_estudiante(self):
        estudiante = Estudiante("Juan Pérez", 20)
        estudiante.agregar_nota(8.5)
        estudiante.agregar_nota(9.0)
        estudiante.agregar_nota(7.8)
        return estudiante