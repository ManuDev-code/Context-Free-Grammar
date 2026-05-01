from PyQt5.QtWidgets import QWidget, QScrollArea, QSizePolicy
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QPainter, QPen, QColor, QFont, QFontMetrics, QBrush
from arboles.NodoArbol import NodoArbol


class LienzoArbol(QWidget):
    """
    Widget personalizado que dibuja un árbol (derivación o AST) usando QPainter.
    Se puede usar dentro de un QScrollArea para expresiones grandes.
    """

    RADIO_NODO = 24
    ALTO_NIVEL = 90
    SEPARACION_H = 64

    # ── Paleta de colores para Árbol de Derivación ────────────────────
    TEMA_DERIVACION = {
        'fondo':            QColor('#0f1117'),
        'relleno_nt':       QColor('#1e3a5f'),
        'borde_nt':         QColor('#4a9eff'),
        'relleno_t':        QColor('#1a3a2a'),
        'borde_t':          QColor('#4aff9e'),
        'texto':            QColor('#e8f4fd'),
        'arista_nt':        QColor('#4a9eff'),
        'arista_t':         QColor('#4aff9e'),
    }

    # ── Paleta de colores para AST (solo terminales = café/naranja) ───
    TEMA_AST = {
        'fondo':            QColor('#0f1117'),
        'relleno_nt':       QColor('#3a2a1a'),   # café (nunca debería verse)
        'borde_nt':         QColor('#ffaa4a'),
        'relleno_t':        QColor('#3a2a1a'),   # café
        'borde_t':          QColor('#ffaa4a'),   # naranja/café
        'texto':            QColor('#fff0d0'),
        'arista_nt':        QColor('#ffaa4a'),
        'arista_t':         QColor('#ffaa4a'),
    }

    def __init__(self, parent=None, tema='derivacion'):
        super().__init__(parent)
        self._raiz: NodoArbol = None
        self._posiciones = {}
        self._ancho_total = 800
        self._alto_total = 500
        self._paleta = self.TEMA_DERIVACION if tema == 'derivacion' else self.TEMA_AST
        self.setMinimumSize(800, 400)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

    def establecer_arbol(self, raiz: NodoArbol):
        self._raiz = raiz
        self._posiciones = {}
        if raiz:
            self._contador_x = [0]
            self._asignar_x(raiz, 0)
            xs = [p[0] for p in self._posiciones.values()]
            ys = [p[1] for p in self._posiciones.values()]
            self._ancho_total = max(xs) + self.SEPARACION_H + self.RADIO_NODO * 2
            self._alto_total = max(ys) + self.ALTO_NIVEL + self.RADIO_NODO
            self.setMinimumSize(
                max(800, self._ancho_total),
                max(400, self._alto_total)
            )
        self.update()

    def _asignar_x(self, nodo: NodoArbol, profundidad: int) -> int:
        """Asignación post-orden de coordenada X para layout limpio."""
        y = profundidad * self.ALTO_NIVEL + self.RADIO_NODO * 2 + 10

        if nodo.es_hoja():
            x = self._contador_x[0] * self.SEPARACION_H + self.RADIO_NODO * 2 + 20
            self._contador_x[0] += 1
            self._posiciones[id(nodo)] = (x, y)
            return x

        xs_hijos = [self._asignar_x(h, profundidad + 1) for h in nodo.hijos]
        x = (xs_hijos[0] + xs_hijos[-1]) // 2
        self._posiciones[id(nodo)] = (x, y)
        return x

    # ── Pintado ───────────────────────────────────────────────────────

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        p = self._paleta

        painter.fillRect(self.rect(), p['fondo'])

        if not self._raiz or not self._posiciones:
            painter.setPen(QPen(QColor('#555'), 1))
            painter.setFont(QFont('Consolas', 13))
            painter.drawText(self.rect(), Qt.AlignCenter, 'Sin árbol que mostrar')
            return

        self._dibujar_aristas(painter, self._raiz, p)
        self._dibujar_nodos(painter, self._raiz, p)

    def _dibujar_aristas(self, painter: QPainter, nodo: NodoArbol, p: dict):
        if id(nodo) not in self._posiciones:
            return
        px, py = self._posiciones[id(nodo)]
        for hijo in nodo.hijos:
            if id(hijo) not in self._posiciones:
                continue
            cx, cy = self._posiciones[id(hijo)]
            color = p['arista_t'] if hijo.es_terminal else p['arista_nt']
            painter.setPen(QPen(color, 2, Qt.SolidLine))
            painter.drawLine(px, py, cx, cy)
            self._dibujar_aristas(painter, hijo, p)

    def _dibujar_nodos(self, painter: QPainter, nodo: NodoArbol, p: dict):
        if id(nodo) not in self._posiciones:
            return
        x, y = self._posiciones[id(nodo)]
        r = self.RADIO_NODO

        relleno = p['relleno_t'] if nodo.es_terminal else p['relleno_nt']
        borde   = p['borde_t']   if nodo.es_terminal else p['borde_nt']

        # Halo (brillo alrededor del nodo)
        halo = QColor(borde)
        halo.setAlpha(55)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(halo))
        painter.drawEllipse(QPoint(x, y), r + 7, r + 7)

        # Círculo principal
        painter.setBrush(QBrush(relleno))
        painter.setPen(QPen(borde, 2))
        painter.drawEllipse(QPoint(x, y), r, r)

        # Texto del símbolo
        fuente = QFont('Consolas', 11, QFont.Bold)
        painter.setFont(fuente)
        painter.setPen(QPen(p['texto']))
        fm = QFontMetrics(fuente)
        tw = fm.horizontalAdvance(nodo.simbolo)
        th = fm.height()
        painter.drawText(x - tw // 2, y + th // 4, nodo.simbolo)

        for hijo in nodo.hijos:
            self._dibujar_nodos(painter, hijo, p)
