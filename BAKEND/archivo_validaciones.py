class Estudiante:
    institucion = "SENA Bogotá"

    def __init__(self, codigo, nombre, edad, programa, ficha, promedio=0.0):
        # Validaciones al crear el objeto
        self.codigo = self._validar_codigo(codigo)
        self.nombre = self._validar_nombre(nombre)
        self.edad = self._validar_edad(edad)
        self.programa = self._validar_programa(programa)
        self.ficha = self._validar_ficha(ficha)
        self.promedio = self._validar_nota(promedio)

        self.materias = []
        self.estado = "Activo"
        self.notas = {}

    # ========== MÉTODOS DE VALIDACIÓN PRIVADOS ==========
    def _validar_codigo(self, codigo):
        if not codigo or not isinstance(codigo, str):
            raise ValueError("El código debe ser un texto no vacío")
        if len(codigo) < 6:
            raise ValueError("El código debe tener mínimo 6 caracteres. Ej: 20261001")
        if not codigo.isalnum():
            raise ValueError("El código solo puede tener letras y números")
        return codigo.upper()

    def _validar_nombre(self, nombre):
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre no puede estar vacío")
        nombre = nombre.strip().title()
        if len(nombre) < 3:
            raise ValueError("El nombre debe tener mínimo 3 letras")
        if not all(c.isalpha() or c.isspace() for c in nombre):
            raise ValueError("El nombre solo puede tener letras y espacios")
        return nombre

    def _validar_edad(self, edad):
        if not isinstance(edad, int):
            raise ValueError("La edad debe ser un número entero")
        if edad < 15 or edad > 80:
            raise ValueError("La edad debe estar entre 15 y 80 años")
        return edad

    def _validar_programa(self, programa):
        if not programa or not isinstance(programa, str):
            raise ValueError("El programa no puede estar vacío")
        programas_validos = ["ADSO", "Análisis y Desarrollo", "Multimedia", "Contabilidad", "Enfermería"]
        programa = programa.strip().title()
        if programa not in programas_validos and len(programa) < 4:
            raise ValueError(f"Programa muy corto. Válidos: {', '.join(programas_validos)}")
        return programa

    def _validar_ficha(self, ficha):
        ficha_str = str(ficha)
        if not ficha_str.isdigit():