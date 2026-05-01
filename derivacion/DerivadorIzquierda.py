from derivacion.Derivador import Derivador
from gramatica.Gramatica import Gramatica


class DerivadorIzquierda(Derivador):
    """
    Derivación por la izquierda:
    En cada paso se expande el no-terminal más a la izquierda.
    """

    def __init__(self, gramatica: Gramatica):
        super().__init__(gramatica)

    def derivar(self, expresion: str) -> list:
        arbol = self._obtener_arbol_nltk(expresion)
        self._pasos = self._pasos_izquierda(arbol)
        return self._pasos
