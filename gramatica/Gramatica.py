from collections import defaultdict
from gramatica.Produccion import Produccion


class Gramatica:
    """
    Representa una Gramática Libre de Contexto (GLC).
    Almacena producciones, no-terminales, terminales y símbolo inicial.
    """

    def __init__(self):
        self._producciones: list = []
        self._no_terminales: set = set()
        self._terminales: set = set()
        self._simbolo_inicial: str = None

    def agregar_produccion(self, prod: Produccion):
        self._producciones.append(prod)
        self._no_terminales.add(prod.izquierda)
        if self._simbolo_inicial is None:
            self._simbolo_inicial = prod.izquierda

    @property
    def producciones(self) -> list:
        return self._producciones

    @property
    def no_terminales(self) -> set:
        return self._no_terminales

    @property
    def terminales(self) -> set:
        return self._terminales

    @property
    def simbolo_inicial(self) -> str:
        return self._simbolo_inicial

    def es_no_terminal(self, s: str) -> bool:
        return s in self._no_terminales

    def es_terminal(self, s: str) -> bool:
        return s in self._terminales

    def calcular_terminales(self):
        todos = set()
        for p in self._producciones:
            for ch in p.derecha:
                if ch != ' ':
                    todos.add(ch)
        self._terminales = todos - self._no_terminales

    def a_cadena_nltk(self) -> str:
        """Convierte la gramática al formato string que entiende nltk.CFG.fromstring()"""
        grupos = defaultdict(list)
        for p in self._producciones:
            tokens = []
            for ch in p.derecha:
                if ch == ' ':
                    continue
                tokens.append(ch if self.es_no_terminal(ch) else f"'{ch}'")
            grupos[p.izquierda].append(' '.join(tokens))

        lineas = []
        if self._simbolo_inicial in grupos:
            lineas.append(f"{self._simbolo_inicial} -> {' | '.join(grupos[self._simbolo_inicial])}")
        for nt, alts in grupos.items():
            if nt != self._simbolo_inicial:
                lineas.append(f"{nt} -> {' | '.join(alts)}")
        return '\n'.join(lineas)

    def __repr__(self):
        return '\n'.join(str(p) for p in self._producciones)
