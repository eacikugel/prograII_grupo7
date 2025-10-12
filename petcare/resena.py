from petcare.usuario import Cliente, Cuidador


class Reseña:
    def __init__(self, cliente: Cliente, cuidador: Cuidador, puntaje: int, comentario: str = ""):
        self.cliente = cliente
        self.cuidador = cuidador
        self.puntaje = puntaje
        self.comentario = comentario

    def mostrar(self):
        pass