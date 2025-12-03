class AccesoPersona:
    def mostrar_info_persona(self, persona) -> None:
        try:
            nombre = persona.get_nombre()
            edad = persona.get_edad()
            print(f"[AccesoPersona] Nombre: {nombre} | Edad: {edad}")
        except AttributeError:
            print("El objeto pasado no parece ser una Persona con los métodos esperados.")
