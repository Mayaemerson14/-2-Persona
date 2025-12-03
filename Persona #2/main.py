# main.py
from Persona import Persona
from Accesopersona import AccesoPersona
from Estudiante import Estudiante
from Curso import Curso

def main():
    print("=== Pruebas básicas de Persona ===")
    p = Persona("Ana", 28)
    p.mostrar_info()

    print("\n=== Probar getters y setters ===")
    print("Nombre:", p.get_nombre())
    print("Edad:", p.get_edad())
    p.set_edad(30)
    print("Edad después de set_edad(30):", p.get_edad())
    try:
        p.set_edad(-5)
    except ValueError as e:
        print("Capture error al intentar set_edad(-5):", e)

    print("\n=== Acceso desde otra clase (AccesoPersona) ===")
    acceso = AccesoPersona()
    acceso.mostrar_info_persona(p)

    print("\n=== Herencia: Estudiante ===")
    est = Estudiante("Carlos", 20, "10°")
    est.mostrar_info()  # sobrescrito incluye grado

    print("\n=== Curso e inscripciones ===")
    curso_python = Curso("Python Básico")
    curso_python.inscribir(est)
    curso_python.inscribir(p)  # también puedes inscribir una Persona (sin grado)
    curso_python.listar_estudiantes()

    print("\n=== Comprobación: hacer nombre privado causa qué problema? ===")
    print("No hay acceso directo a p.__nombre (AttributeError si se intenta).")
    try:
        print(p.__nombre)  # esto fallará
    except Exception as e:
        print("Intento de acceso directo a '__nombre' falla:", type(e).__name__, e)
    print("Por eso usamos get_nombre() para respetar encapsulamiento.")

if __name__ == "__main__":
    main()
