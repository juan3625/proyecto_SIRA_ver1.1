from abc import ABC, abstractmethod
from datetime import datetime


class Publicacion(ABC):

    def __init__(self, titulo: str, descripcion: str, autor: str):
        self.__titulo = titulo
        self.__descripcion = descripcion
        self.__autor = autor
        self.__fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    @property
    def titulo(self):
        return self.__titulo

    @property
    def descripcion(self):
        return self.__descripcion

    @property
    def autor(self):
        return self.__autor

    @property
    def fecha(self):
        return self.__fecha

    @titulo.setter
    def titulo(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El título no puede estar vacío.")
        self.__titulo = valor.strip()

    @abstractmethod
    def mostrar(self):
        pass

    @abstractmethod
    def tipo(self) -> str:
        pass

    def resumen(self):
        return f"[{self.tipo()}] {self.titulo} — {self.autor}"


class Tarea(Publicacion):

    def __init__(self, titulo, descripcion, autor, fecha_limite, puntos):
        super().__init__(titulo, descripcion, autor)
        self.__fecha_limite = fecha_limite
        self.__puntos = puntos
        self.__entregas = {}

    def tipo(self):
        return "TAREA"

    def mostrar(self):
        print(f"\n  Tarea     : {self.titulo}")
        print(f"  Descripción: {self.descripcion}")
        print(f"  Autor     : {self.autor}")
        print(f"  Límite    : {self.__fecha_limite}")
        print(f"  Puntos    : {self.__puntos}")
        print(f"  Entregas  : {len(self.__entregas)}")

    def entregar(self, alumno: str):
        if alumno in self.__entregas:
            raise ValueError(f"'{alumno}' ya entregó esta tarea.")
        self.__entregas[alumno] = None
        print(f"  Entrega registrada para '{alumno}'.")

    def calificar(self, alumno: str, nota: float):
        if alumno not in self.__entregas:
            raise KeyError(f"'{alumno}' no ha entregado la tarea.")
        if not (0 <= nota <= self.__puntos):
            raise ValueError(f"La nota debe estar entre 0 y {self.__puntos}.")
        self.__entregas[alumno] = nota
        print(f"  '{alumno}' recibió {nota}/{self.__puntos}.")

    def ver_calificaciones(self):
        if not self.__entregas:
            print("  Sin entregas.")
            return
        for alumno, nota in self.__entregas.items():
            estado = f"{nota}/{self.__puntos}" if nota is not None else "pendiente"
            print(f"  {alumno}: {estado}")


class Examen(Publicacion):

    def __init__(self, titulo, descripcion, autor, duracion_min, num_preguntas):
        super().__init__(titulo, descripcion, autor)
        self.__duracion_min = duracion_min
        self.__num_preguntas = num_preguntas

    def tipo(self):
        return "EXAMEN"

    def mostrar(self):
        print(f"\n  Examen    : {self.titulo}")
        print(f"  Descripción: {self.descripcion}")
        print(f"  Autor     : {self.autor}")
        print(f"  Duración  : {self.__duracion_min} minutos")
        print(f"  Preguntas : {self.__num_preguntas}")


class Anuncio(Publicacion):

    def __init__(self, titulo, descripcion, autor, urgente=False):
        super().__init__(titulo, descripcion, autor)
        self.__urgente = urgente

    def tipo(self):
        return "URGENTE" if self.__urgente else "ANUNCIO"

    def mostrar(self):
        print(f"\n  Anuncio   : {self.titulo}")
        print(f"  Mensaje   : {self.descripcion}")
        print(f"  Autor     : {self.autor}")
        print(f"  Fecha     : {self.fecha}")
        print(f"  Urgente   : {'Sí' if self.__urgente else 'No'}")


class Aula:

    def __init__(self, nombre: str, codigo: str):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__publicaciones: list[Publicacion] = []
        self.__alumnos: list[str] = []

    @property
    def nombre(self):
        return self.__nombre

    @property
    def codigo(self):
        return self.__codigo

    def inscribir(self, alumno: str):
        if alumno in self.__alumnos:
            raise ValueError(f"'{alumno}' ya está inscrito.")
        self.__alumnos.append(alumno)
        print(f"  Alumno '{alumno}' inscrito.")

    def publicar(self, pub: Publicacion):
        self.__publicaciones.append(pub)
        print(f"  Publicado: {pub.resumen()}")

    def listar(self):
        if not self.__publicaciones:
            print("  Sin publicaciones.")
            return
        for i, pub in enumerate(self.__publicaciones, 1):
            print(f"  {i}. {pub.resumen()}")

    def ver(self, indice: int):
        if not (1 <= indice <= len(self.__publicaciones)):
            raise IndexError("Índice de publicación inválido.")
        self.__publicaciones[indice - 1].mostrar()
        return self.__publicaciones[indice - 1]

    def alumnos(self):
        if not self.__alumnos:
            print("  Sin alumnos.")
            return
        for a in self.__alumnos:
            print(f"  - {a}")


class Sonia:

    def __init__(self):
        self.__aulas: dict[str, Aula] = {}

    def crear_aula(self, nombre: str, codigo: str):
        if codigo in self.__aulas:
            raise ValueError(f"Ya existe un aula con código '{codigo}'.")
        aula = Aula(nombre, codigo)
        self.__aulas[codigo] = aula
        print(f"  Aula '{nombre}' creada (código: {codigo}).")
        return aula

    def obtener_aula(self, codigo: str) -> Aula:
        if codigo not in self.__aulas:
            raise KeyError(f"No existe un aula con código '{codigo}'.")
        return self.__aulas[codigo]

    def listar_aulas(self):
        if not self.__aulas:
            print("  Sin aulas.")
            return
        for cod, aula in self.__aulas.items():
            print(f"  [{cod}] {aula.nombre}")


# ── Demo ───────────────────────────────────────────────────

sonia = Sonia()
sonia.crear_aula("Ingeniería de Software", "IS-201")
aula = sonia.obtener_aula("IS-201")

for alumno in ["Ana Torres", "Luis Pérez", "Sara López"]:
    aula.inscribir(alumno)

try:
    aula.inscribir("Ana Torres")
except ValueError as e:
    print(f"  Error: {e}")

tarea = Tarea("Ensayo Redes Neuronales", "Mínimo 3 páginas APA.", "Prof. García", "20/06/2026", 100)
examen = Examen("Parcial de Algoritmos", "Temas 1 al 5.", "Prof. Ríos", 90, 20)
anuncio = Anuncio("Cambio de horario", "La clase del viernes pasa a las 8AM.", "Coordinación", urgente=True)

print()
aula.publicar(tarea)
aula.publicar(examen)
aula.publicar(anuncio)

print()
tarea.entregar("Ana Torres")
tarea.entregar("Luis Pérez")

try:
    tarea.entregar("Ana Torres")
except ValueError as e:
    print(f"  Error: {e}")

tarea.calificar("Ana Torres", 95)

try:
    tarea.calificar("Ana Torres", 150)
except ValueError as e:
    print(f"  Error: {e}")

try:
    tarea.calificar("Sara López", 80)
except KeyError as e:
    print(f"  Error: {e}")

print("\n--- Alumnos ---")
aula.alumnos()

print("\n--- Publicaciones ---")
aula.listar()

print("\n--- Detalle publicación 1 ---")
aula.ver(1)

try:
    aula.ver(99)
except IndexError as e:
    print(f"  Error: {e}")

print("\n--- Calificaciones ---")
tarea.ver_calificaciones()

try:
    sonia.crear_aula("Otra", "IS-201")
except ValueError as e:
    print(f"  Error: {e}")

try:
    sonia.obtener_aula("XX-999")
except KeyError as e:
    print(f"  Error: {e}")