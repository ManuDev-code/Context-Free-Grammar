class Produccion:
    """
    Representa una regla de producción de una Gramática Libre de Contexto.
    Ejemplo: E -> E + T
    """

    def __init__(self, izquierda: str, derecha: str):
        self._izquierda = izquierda.strip()
        self._derecha = derecha.strip()

    @property
    def izquierda(self) -> str:
        return self._izquierda

    @property
    def derecha(self) -> str:
        return self._derecha

    def __repr__(self):
        return f"{self._izquierda} -> {self._derecha}"

    def __eq__(self, otro):
        if isinstance(otro, Produccion):
            return self._izquierda == otro._izquierda and self._derecha == otro._derecha
        return False

    def __hash__(self):
        return hash((self._izquierda, self._derecha))
