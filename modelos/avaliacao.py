class Avaliacao:
    def __init__(self, cliente, restaurante, nota, comentario):
        self._cliente = cliente
        self._restaurante = restaurante
        self._nota = nota
        self._comentario = comentario

    def __str__(self):  # Espaço entre nome e parênteses
        return f"{self._cliente} avaliou o restaurante {self._restaurante} com {self._nota} estrelas."