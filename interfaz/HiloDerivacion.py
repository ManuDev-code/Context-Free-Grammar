from PyQt5.QtCore import QThread, pyqtSignal
from gramatica.Gramatica import Gramatica
from derivacion.DerivadorIzquierda import DerivadorIzquierda
from derivacion.DerivadorDerecha import DerivadorDerecha
from arboles.ArbolDerivacion import ArbolDerivacion
from arboles.ConstructorAST import ConstructorAST


class HiloDerivacion(QThread):
    """
    Ejecuta la derivación y construcción de árboles en un hilo separado
    para no bloquear la interfaz gráfica durante el cálculo.
    """

    terminado = pyqtSignal(list, object, object)   # pasos, raiz_derivacion, raiz_ast
    error     = pyqtSignal(str)

    def __init__(self, gramatica: Gramatica, expresion: str, izquierda: bool):
        super().__init__()
        self._gramatica  = gramatica
        self._expresion  = expresion
        self._izquierda  = izquierda

    def run(self):
        try:
            # 1. Derivación paso a paso
            if self._izquierda:
                derivador = DerivadorIzquierda(self._gramatica)
            else:
                derivador = DerivadorDerecha(self._gramatica)
            pasos = derivador.derivar(self._expresion)

            # 2. Árbol de derivación completo
            arbol_deriv = ArbolDerivacion(self._gramatica)
            raiz_deriv  = arbol_deriv.construir(self._expresion)

            # 3. AST simplificado
            constructor_ast = ConstructorAST(self._gramatica)
            raiz_ast = constructor_ast.construir(raiz_deriv)

            self.terminado.emit(pasos, raiz_deriv, raiz_ast)

        except Exception as e:
            self.error.emit(str(e))
