class Persona:

    def __init__(self, nombre: str, edad: int):
        self.__nombre = nombre
        self.__edad = None
        self.set_edad(edad)

    def get_nombre(self) -> str:
        return self.__nombre

    def set_nombre(self, nombre: str) -> None:
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = nombre

    def get_edad(self) -> int:
        return self.__edad

    def set_edad(self, edad: int) -> None:
        if not isinstance(edad, int):
            raise TypeError("La edad debe ser un número entero.")
        if edad < 0:
            raise ValueError("La edad debe ser un valor positivo.")
        self.__edad = edad

    def mostrar_info(self) -> None:
        print(f"Nombre: {self.get_nombre()} | Edad: {self.get_edad()}")
