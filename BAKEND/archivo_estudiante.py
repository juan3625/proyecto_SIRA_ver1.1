class Estudiante:
    # Atributo de clase
    institucion = "SENA Bogotá"

    def __init__(self, codigo, nombre, edad, programa, ficha, promedio=0.0):
        # Atributos principales
        self.codigo = codigo
        self.nombre = nombre
        self.edad = edad
        self.programa = programa
        self.ficha = ficha
        self.promedio = promedio

        # Atributos extra que le dan más cuerpo
        self.materias = [] # Lista de materias
        self.estado = "Activo" # Activo, Inactivo, Graduado
        self.notas = {} # Diccionario: materia -> nota

    # Métodos para gestionar el estudiante
    def matricular_materia(self, materia):
        if materia not in self.materias:
            self.materias.append(materia)
            self.notas[materia] = 0.0
            print(f"{self.nombre} se matriculó en {materia}")
        else:
            print(f"Ya estás matriculado en {materia}")

    def asignar_nota(self, materia, nota):
        if materia in self.materias:
            if 0 <= nota