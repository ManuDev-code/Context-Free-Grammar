class NodoArbol:
    """
    Nodo de un árbol de derivación o AST.
    Contiene un símbolo y la lista de sus nodos hijos.
    """

    def __init__(self, simbolo: str, es_terminal: bool = False):
        self._simbolo = simbolo
        self._es_terminal = es_terminal
        self._hijos: list = []
        self._padre: 'NodoArbol' = None

    @property
    def simbolo(self) -> str:
        return self._simbolo

    @property
    def es_terminal(self) -> bool:
        return self._es_terminal

    @property
    def hijos(self) -> list:
        return self._hijos

    @property
    def padre(self):
        return self._padre

    def agregar_hijo(self, hijo: 'NodoArbol'):
        hijo._padre = self
        self._hijos.append(hijo)

    def es_hoja(self) -> bool:
        return len(self._hijos) == 0

    def __repr__(self):
        return f"Nodo({self._simbolo}, hijos={len(self._hijos)})"
