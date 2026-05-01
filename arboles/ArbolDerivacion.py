from gramatica.Gramatica import Gramatica
from arboles.NodoArbol import NodoArbol


class ArbolDerivacion:
    """
    Construye el árbol de derivación completo usando NLTK CFG + ChartParser.
    """

    def __init__(self, gramatica: Gramatica):
        self._gramatica = gramatica
        self._raiz: NodoArbol = None

    @property
    def raiz(self) -> NodoArbol:
        return self._raiz

    def construir(self, expresion: str) -> NodoArbol:
        """Analiza la expresión y retorna la raíz del árbol de derivación."""
        from nltk import CFG, ChartParser

        cfg = CFG.fromstring(self._gramatica.a_cadena_nltk())
        tokens = [ch for ch in expresion if ch != ' ']
        analizador = ChartParser(cfg)
        arboles = list(analizador.parse(tokens))

        if not arboles:
            raise ValueError(
                f"La expresión '{expresion}' no es válida para esta gramática."
            )

        self._raiz = self._convertir(arboles[0])
        return self._raiz

    def _convertir(self, arbol_nltk) -> NodoArbol:
        """Convierte recursivamente un árbol NLTK a NodoArbol."""
        import nltk
        if isinstance(arbol_nltk, nltk.Tree):
            nodo = NodoArbol(arbol_nltk.label(), es_terminal=False)
            for hijo in arbol_nltk:
                nodo.agregar_hijo(self._convertir(hijo))
            return nodo
        else:
            return NodoArbol(str(arbol_nltk), es_terminal=True)
