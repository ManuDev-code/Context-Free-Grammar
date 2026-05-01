from abc import ABC, abstractmethod
from gramatica.Gramatica import Gramatica


class Derivador(ABC):
    """
    Clase base abstracta para las estrategias de derivación.
    Usa el árbol de análisis de NLTK para reconstruir los pasos
    de derivación en el orden correcto (izquierda o derecha).
    """

    def __init__(self, gramatica: Gramatica):
        self._gramatica = gramatica
        self._pasos: list = []

    @property
    def pasos(self) -> list:
        return self._pasos

    @abstractmethod
    def derivar(self, expresion: str) -> list:
        """
        Ejecuta la derivación y devuelve la lista de formas sentenciales
        desde el símbolo inicial hasta la expresión objetivo.
        """
        pass

    def _obtener_arbol_nltk(self, expresion: str):
        from nltk import CFG, ChartParser
        cfg = CFG.fromstring(self._gramatica.a_cadena_nltk())
        tokens = [ch for ch in expresion if ch != ' ']
        arboles = list(ChartParser(cfg).parse(tokens))
        if not arboles:
            raise ValueError(
                f"La expresión '{expresion}' no puede derivarse con esta gramática."
            )
        return arboles[0]

    def _pasos_izquierda(self, arbol_nltk) -> list:
        """Reconstruye la derivación por la izquierda desde el árbol NLTK."""
        import nltk
        pasos = [arbol_nltk.label()]
        frontera = [(arbol_nltk.label(), arbol_nltk)]

        while True:
            idx = next(
                (i for i, (_, sub) in enumerate(frontera) if isinstance(sub, nltk.Tree)),
                None
            )
            if idx is None:
                break
            _, sub = frontera[idx]
            expansion = [
                (h.label(), h) if isinstance(h, nltk.Tree) else (str(h), str(h))
                for h in sub
            ]
            frontera = frontera[:idx] + expansion + frontera[idx + 1:]
            pasos.append(''.join(e for e, _ in frontera))

        return pasos

    def _pasos_derecha(self, arbol_nltk) -> list:
        """Reconstruye la derivación por la derecha desde el árbol NLTK."""
        import nltk
        pasos = [arbol_nltk.label()]
        frontera = [(arbol_nltk.label(), arbol_nltk)]

        while True:
            idx = next(
                (i for i in range(len(frontera) - 1, -1, -1)
                 if isinstance(frontera[i][1], nltk.Tree)),
                None
            )
            if idx is None:
                break
            _, sub = frontera[idx]
            expansion = [
                (h.label(), h) if isinstance(h, nltk.Tree) else (str(h), str(h))
                for h in sub
            ]
            frontera = frontera[:idx] + expansion + frontera[idx + 1:]
            pasos.append(''.join(e for e, _ in frontera))

        return pasos
