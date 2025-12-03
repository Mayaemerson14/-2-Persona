
from Persona import Persona

class Estudiante(Persona):
    """
    Estudiante extiende Persona y añade atributo 'grado'.
    Sobrescribe mostrar_info para incluir grado.
    """
    def __init__(self, nombre: str, edad: int, grado: str):
        super().__init__(nombre, edad)
        self.grado = grado 

    
    def mostrar_info(self) -> None:
        print(f"Nombre: {self.get_nombre()} | Edad: {self.get_edad()} | Grado: {self.grado}")
