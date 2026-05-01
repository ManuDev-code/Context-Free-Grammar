from arboles.NodoArbol import NodoArbol
from gramatica.Gramatica import Gramatica


class ConstructorAST:
    """
    Construye el Árbol Sintáctico Abstracto (AST) desde el árbol de derivación.

    Resultado: SOLO terminales significativos (operadores y operandos).
    Los no-terminales E, T, F, etc. desaparecen completamente.

    Algoritmo post-orden:
      · Hoja terminal puntuación '(' ')' → None (eliminada)
      · Hoja terminal significativa       → conservada
      · Nodo NT con 0 hijos útiles        → None
      · Nodo NT con 1 hijo útil           → ese hijo (colapso)
      · Nodo NT con 2+ hijos útiles       → el operador (+,-,*,/) se
        convierte en raíz y los demás son sus hijos izquierdo/derecho.
        Si no hay operador, devuelve el primer hijo.
    """

    PUNTUACION = {'(', ')'}
    OPERADORES = {'+', '-', '*', '/'}

    def __init__(self, gramatica: Gramatica):
        self._gramatica = gramatica

    def construir(self, raiz: NodoArbol) -> NodoArbol:
        return self._reducir(raiz)

    def _reducir(self, nodo: NodoArbol):
        # ── Hoja terminal ─────────────────────────────────────────────
        if nodo.es_hoja():
            if nodo.simbolo in self.PUNTUACION:
                return None
            return NodoArbol(nodo.simbolo, es_terminal=True)

        # ── Reducir hijos ─────────────────────────────────────────────
        hijos = [r for h in nodo.hijos
                 if (r := self._reducir(h)) is not None]

        if not hijos:
            return None
        if len(hijos) == 1:
            return hijos[0]

        # ── 2+ hijos: buscar operador terminal directo (NO con hijos) ─
        ops      = [h for h in hijos
                    if h.es_terminal and h.simbolo in self.OPERADORES and h.es_hoja()]
        operands = [h for h in hijos
                    if not (h.es_terminal and h.simbolo in self.OPERADORES and h.es_hoja())]

        if len(ops) == 1:
            raiz_op = NodoArbol(ops[0].simbolo, es_terminal=True)
            for op in operands:
                raiz_op.agregar_hijo(op)
            return raiz_op

        # Sin operador a nivel directo → devolver primer hijo
        return hijos[0]
