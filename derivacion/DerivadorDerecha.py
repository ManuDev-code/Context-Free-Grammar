from derivacion.Derivador import Derivador
from gramatica.Gramatica import Gramatica


class DerivadorDerecha(Derivador):
    """
    Derivación por la derecha (derivación canónica):
    En cada paso se expande el no-terminal más a la derecha.
    """

    def __init__(self, gramatica: Gramatica):
        super().__init__(gramatica)

    def derivar(self, expresion: str) -> list:
        arbol = self._obtener_arbol_nltk(expresion)
        self._pasos = self._pasos_derecha(arbol)
        return self._pasos
