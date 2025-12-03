class Curso:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estudiantes = []

    def inscribir(self, estudiante) -> None:
        if not hasattr(estudiante, "get_nombre"):
            raise TypeError("Solo se pueden inscribir objetos tipo Estudiante/Persona.")
        self.estudiantes.append(estudiante)
        print(f"Se inscribió a {estudiante.get_nombre()} en el curso {self.nombre}.")

    def listar_estudiantes(self) -> None:
        print(f"Listado de estudiantes en {self.nombre}:")
        if not self.estudiantes:
            print("  (Sin estudiantes)")
            return
        for i, e in enumerate(self.estudiantes, start=1):
            grado = getattr(e, "grado", None)
            if grado is not None:
                print(f"  {i}. {e.get_nombre()} - Edad: {e.get_edad()} - Grado: {grado}")
            else:
                print(f"  {i}. {e.get_nombre()} - Edad: {e.get_edad()}")
