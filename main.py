# Programa principal
# Punto de entrada del sistema

from escuela_app.servicios.estudiante_service import EstudianteService

def main():
    servicio = EstudianteService()
    estudiante = servicio.crear_estudiante()

    print("Estudiante:", estudiante.nombre)
    print("Edad:", estudiante.edad)
    print("Promedio:", estudiante.calcular_promedio())

if __name__ == "__main__":
    main()