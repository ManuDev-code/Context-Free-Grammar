import os
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit,
    QFileDialog, QRadioButton, QButtonGroup,
    QTabWidget, QScrollArea, QFrame,
    QMessageBox, QProgressBar, QGroupBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from gramatica.AnalizadorJFF import AnalizadorJFF
from gramatica.Gramatica import Gramatica
from interfaz.HiloDerivacion import HiloDerivacion
from interfaz.LienzoArbol import LienzoArbol


ESTILO = """
QMainWindow, QWidget#central {
    background-color: #0d1117;
}
/* ── Panel izquierdo ── */
QWidget#panel_izq {
    background-color: #161b22;
    border-right: 1px solid #30363d;
}
/* ── Títulos y etiquetas ── */
QLabel#lbl_titulo {
    color: #4a9eff;
    font-size: 20px;
    font-weight: bold;
    font-family: 'Consolas', monospace;
    padding: 6px 0;
}
QLabel#lbl_subtitulo {
    color: #8b949e;
    font-size: 11px;
    font-family: 'Consolas', monospace;
}
QLabel#lbl_seccion {
    color: #c9d1d9;
    font-size: 12px;
    font-weight: bold;
    font-family: 'Consolas', monospace;
    padding: 2px 0;
}
QLabel#lbl_gramatica {
    color: #4aff9e;
    font-size: 11px;
    font-family: 'Consolas', monospace;
    background-color: #0d1117;
    border: 1px solid #30363d;
    border-radius: 5px;
    padding: 8px;
}
QLabel#lbl_archivo {
    color: #4aff9e;
    font-size: 11px;
    font-family: 'Consolas', monospace;
}
QLabel#lbl_estado {
    color: #8b949e;
    font-size: 11px;
    font-family: 'Consolas', monospace;
    padding: 2px 0;
}
/* ── Botones ── */
QPushButton#btn_cargar {
    background-color: #1f6feb;
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 9px 16px;
    font-size: 12px;
    font-family: 'Consolas', monospace;
    font-weight: bold;
}
QPushButton#btn_cargar:hover   { background-color: #388bfd; }
QPushButton#btn_cargar:pressed { background-color: #1158c7; }

QPushButton#btn_generar {
    background-color: #238636;
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-size: 13px;
    font-family: 'Consolas', monospace;
    font-weight: bold;
}
QPushButton#btn_generar:hover    { background-color: #2ea043; }
QPushButton#btn_generar:pressed  { background-color: #196c2e; }
QPushButton#btn_generar:disabled { background-color: #21262d; color: #484f58; }

QPushButton#btn_limpiar {
    background-color: #21262d;
    color: #8b949e;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 10px 16px;
    font-size: 12px;
    font-family: 'Consolas', monospace;
}
QPushButton#btn_limpiar:hover { background-color: #30363d; color: #c9d1d9; }

/* ── Entrada de texto ── */
QLineEdit#entrada_expr {
    background-color: #0d1117;
    color: #c9d1d9;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 9px 12px;
    font-size: 14px;
    font-family: 'Consolas', monospace;
}
QLineEdit#entrada_expr:focus { border: 1px solid #4a9eff; }

/* ── Área de texto pasos ── */
QTextEdit#area_pasos {
    background-color: #0d1117;
    color: #c9d1d9;
    border: 1px solid #30363d;
    border-radius: 6px;
    font-size: 12px;
    font-family: 'Consolas', monospace;
    padding: 6px;
}

/* ── GroupBox derivación ── */
QGroupBox {
    color: #8b949e;
    font-family: 'Consolas', monospace;
    font-size: 11px;
    border: 1px solid #30363d;
    border-radius: 5px;
    margin-top: 6px;
    padding-top: 6px;
}
QGroupBox::title { subcontrol-origin: margin; left: 8px; padding: 0 3px; }

QRadioButton {
    color: #c9d1d9;
    font-family: 'Consolas', monospace;
    font-size: 12px;
    spacing: 6px;
}
QRadioButton::indicator {
    width: 15px; height: 15px;
    border-radius: 8px;
    border: 2px solid #4a9eff;
    background: #0d1117;
}
QRadioButton::indicator:checked { background: #4a9eff; }

/* ── Pestañas ── */
QTabWidget::pane {
    border: 1px solid #30363d;
    border-radius: 5px;
    background: #0d1117;
}
QTabBar::tab {
    background: #161b22;
    color: #8b949e;
    padding: 9px 20px;
    font-family: 'Consolas', monospace;
    font-size: 11px;
    border: 1px solid #30363d;
    border-bottom: none;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
}
QTabBar::tab:selected      { background: #0d1117; color: #4a9eff; border-bottom: 2px solid #4a9eff; }
QTabBar::tab:hover:!selected { background: #21262d; color: #c9d1d9; }

/* ── Scroll ── */
QScrollArea { border: none; background: #0d1117; }
QScrollBar:vertical   { background: #161b22; width: 7px;  border-radius: 3px; }
QScrollBar:horizontal { background: #161b22; height: 7px; border-radius: 3px; }
QScrollBar::handle:vertical, QScrollBar::handle:horizontal {
    background: #30363d; border-radius: 3px;
}

/* ── Barra de progreso ── */
QProgressBar {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 3px;
    height: 5px;
}
QProgressBar::chunk { background-color: #4a9eff; border-radius: 3px; }
"""


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        self._gramatica: Gramatica = None
        self._hilo: HiloDerivacion = None
        self._construir_ui()
        self.setStyleSheet(ESTILO)

    # ══════════════════════════════════════════════════════════════════
    #  Construcción de la interfaz
    # ══════════════════════════════════════════════════════════════════

    def _construir_ui(self):
        self.setWindowTitle("Generador de Árboles Sintácticos CFG")
        self.setMinimumSize(1200, 780)
        self.resize(1380, 880)

        central = QWidget()
        central.setObjectName('central')
        self.setCentralWidget(central)

        layout_main = QHBoxLayout(central)
        layout_main.setContentsMargins(0, 0, 0, 0)
        layout_main.setSpacing(0)

        # ── Panel izquierdo ───────────────────────────────────────────
        panel_izq = QWidget()
        panel_izq.setObjectName('panel_izq')
        panel_izq.setFixedWidth(350)
        layout_izq = QVBoxLayout(panel_izq)
        layout_izq.setContentsMargins(18, 22, 18, 18)
        layout_izq.setSpacing(14)

        # Título
        lbl_titulo = QLabel("Generador de Árboles CFG")
        lbl_titulo.setObjectName('lbl_titulo')
        layout_izq.addWidget(lbl_titulo)

        lbl_subtitulo = QLabel("Derivación  ·  Árbol de Análisis  ·  AST")
        lbl_subtitulo.setObjectName('lbl_subtitulo')
        layout_izq.addWidget(lbl_subtitulo)

        linea = QFrame()
        linea.setFrameShape(QFrame.HLine)
        linea.setStyleSheet("background: #30363d;")
        linea.setFixedHeight(1)
        layout_izq.addWidget(linea)

        # ── Sección 1: Archivo ────────────────────────────────────────
        lbl_s1 = QLabel("① Archivo de Gramática (.jff)")
        lbl_s1.setObjectName('lbl_seccion')
        layout_izq.addWidget(lbl_s1)

        btn_cargar = QPushButton("📂  Cargar Archivo de Gramática")
        btn_cargar.setObjectName('btn_cargar')
        btn_cargar.clicked.connect(self._cargar_gramatica)
        layout_izq.addWidget(btn_cargar)

        self._lbl_archivo = QLabel("Ningún archivo cargado")
        self._lbl_archivo.setObjectName('lbl_archivo')
        self._lbl_archivo.setWordWrap(True)
        layout_izq.addWidget(self._lbl_archivo)

        self._lbl_gramatica = QLabel("Las reglas de producción aparecerán aquí...")
        self._lbl_gramatica.setObjectName('lbl_gramatica')
        self._lbl_gramatica.setWordWrap(True)
        self._lbl_gramatica.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self._lbl_gramatica.setMinimumHeight(110)
        self._lbl_gramatica.setMaximumHeight(175)
        layout_izq.addWidget(self._lbl_gramatica)

        # ── Sección 2: Expresión ──────────────────────────────────────
        lbl_s2 = QLabel("② Expresión Objetivo")
        lbl_s2.setObjectName('lbl_seccion')
        layout_izq.addWidget(lbl_s2)

        self._entrada_expr = QLineEdit()
        self._entrada_expr.setObjectName('entrada_expr')
        self._entrada_expr.setPlaceholderText("Ej:  a+b*x   ó   (5*x)+y")
        self._entrada_expr.returnPressed.connect(self._generar)
        layout_izq.addWidget(self._entrada_expr)

        # ── Sección 3: Tipo de derivación ─────────────────────────────
        lbl_s3 = QLabel("③ Tipo de Derivación")
        lbl_s3.setObjectName('lbl_seccion')
        layout_izq.addWidget(lbl_s3)

        grupo_deriv = QGroupBox("Seleccionar estrategia de derivación")
        layout_grupo = QVBoxLayout(grupo_deriv)
        layout_grupo.setSpacing(6)

        self._radio_izq = QRadioButton("⬅  Derivación por la Izquierda")
        self._radio_der = QRadioButton("➡  Derivación por la Derecha")
        self._radio_izq.setChecked(True)
        self._grupo_radios = QButtonGroup()
        self._grupo_radios.addButton(self._radio_izq)
        self._grupo_radios.addButton(self._radio_der)

        layout_grupo.addWidget(self._radio_izq)
        layout_grupo.addWidget(self._radio_der)
        layout_izq.addWidget(grupo_deriv)

        # ── Botones Generar / Limpiar ─────────────────────────────────
        fila_btns = QHBoxLayout()
        fila_btns.setSpacing(8)

        self._btn_generar = QPushButton("▶  Generar")
        self._btn_generar.setObjectName('btn_generar')
        self._btn_generar.setEnabled(False)
        self._btn_generar.clicked.connect(self._generar)
        fila_btns.addWidget(self._btn_generar)

        btn_limpiar = QPushButton("✕  Limpiar")
        btn_limpiar.setObjectName('btn_limpiar')
        btn_limpiar.clicked.connect(self._limpiar)
        fila_btns.addWidget(btn_limpiar)

        layout_izq.addLayout(fila_btns)

        # Barra de progreso (oculta hasta que se procesa)
        self._progreso = QProgressBar()
        self._progreso.setVisible(False)
        self._progreso.setRange(0, 0)
        layout_izq.addWidget(self._progreso)

        # Etiqueta de estado
        self._lbl_estado = QLabel("Cargue un archivo de gramática para comenzar.")
        self._lbl_estado.setObjectName('lbl_estado')
        self._lbl_estado.setWordWrap(True)
        layout_izq.addWidget(self._lbl_estado)

        layout_izq.addStretch()

        # Pie de página
        pie = QLabel("ST0244 — Universidad EAFIT\nLenguajes de Programación y Paradigmas")
        pie.setObjectName('lbl_estado')
        pie.setAlignment(Qt.AlignCenter)
        layout_izq.addWidget(pie)

        layout_main.addWidget(panel_izq)

        # ── Panel derecho (pestañas de resultados) ────────────────────
        panel_der = QWidget()
        layout_der = QVBoxLayout(panel_der)
        layout_der.setContentsMargins(14, 14, 14, 14)
        layout_der.setSpacing(6)

        self._tabs = QTabWidget()

        # Pestaña 1 — Pasos de derivación
        tab_pasos = QWidget()
        l_pasos = QVBoxLayout(tab_pasos)
        l_pasos.setContentsMargins(8, 8, 8, 8)
        lbl_enc_pasos = QLabel("Secuencia de derivación paso a paso:")
        lbl_enc_pasos.setObjectName('lbl_estado')
        l_pasos.addWidget(lbl_enc_pasos)
        self._area_pasos = QTextEdit()
        self._area_pasos.setObjectName('area_pasos')
        self._area_pasos.setReadOnly(True)
        self._area_pasos.setPlaceholderText(
            "Los pasos de derivación aparecerán aquí después de presionar Generar.\n\n"
            "Cada línea muestra la forma sentencial después de una expansión."
        )
        l_pasos.addWidget(self._area_pasos)
        self._tabs.addTab(tab_pasos, "📋  Pasos de Derivación")

        # Pestaña 2 — Árbol de derivación
        tab_arbol = QWidget()
        l_arbol = QVBoxLayout(tab_arbol)
        l_arbol.setContentsMargins(4, 4, 4, 4)
        lbl_enc_arbol = QLabel(
            "Árbol de Derivación — cada expansión de la gramática se muestra como un nodo."
        )
        lbl_enc_arbol.setObjectName('lbl_estado')
        l_arbol.addWidget(lbl_enc_arbol)
        self._scroll_deriv = QScrollArea()
        self._scroll_deriv.setWidgetResizable(True)
        self._lienzo_deriv = LienzoArbol(tema='derivacion')
        self._scroll_deriv.setWidget(self._lienzo_deriv)
        l_arbol.addWidget(self._scroll_deriv)
        self._tabs.addTab(tab_arbol, "🌳  Árbol de Derivación")

        # Pestaña 3 — AST
        tab_ast = QWidget()
        l_ast = QVBoxLayout(tab_ast)
        l_ast.setContentsMargins(4, 4, 4, 4)
        lbl_enc_ast = QLabel(
            "Árbol Sintáctico Abstracto (AST) — solo operadores y operandos, sin nodos intermedios."
        )
        lbl_enc_ast.setObjectName('lbl_estado')
        l_ast.addWidget(lbl_enc_ast)
        self._scroll_ast = QScrollArea()
        self._scroll_ast.setWidgetResizable(True)
        self._lienzo_ast = LienzoArbol(tema='ast')
        self._scroll_ast.setWidget(self._lienzo_ast)
        l_ast.addWidget(self._scroll_ast)
        self._tabs.addTab(tab_ast, "🔷  AST")

        layout_der.addWidget(self._tabs)
        layout_main.addWidget(panel_der)

    # ══════════════════════════════════════════════════════════════════
    #  Lógica de eventos
    # ══════════════════════════════════════════════════════════════════

    def _cargar_gramatica(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar Archivo de Gramática",
            "",
            "Archivos JFLAP de Gramática (*.jff);;Todos los archivos (*)"
        )
        if not ruta:
            return
        try:
            analizador = AnalizadorJFF(ruta)
            self._gramatica = analizador.analizar()
            nombre = os.path.basename(ruta)
            self._lbl_archivo.setText(f"✔  {nombre}")
            self._lbl_gramatica.setText(self._formatear_gramatica(self._gramatica))
            self._btn_generar.setEnabled(True)
            self._set_estado(
                f"Gramática cargada: {len(self._gramatica.producciones)} reglas  |  "
                f"Símbolo inicial: {self._gramatica.simbolo_inicial}",
                exito=True
            )
        except Exception as e:
            QMessageBox.critical(self, "Error al cargar", str(e))
            self._set_estado(f"Error: {e}", exito=False)

    def _formatear_gramatica(self, g: Gramatica) -> str:
        from collections import defaultdict
        grupos = defaultdict(list)
        for p in g.producciones:
            grupos[p.izquierda].append(p.derecha)
        lineas = []
        for nt, derechos in grupos.items():
            marca = "★ " if nt == g.simbolo_inicial else "  "
            lineas.append(f"{marca}{nt} → {' | '.join(derechos)}")
        return '\n'.join(lineas)

    def _generar(self):
        if not self._gramatica:
            QMessageBox.warning(self, "Sin gramática",
                                "Por favor cargue un archivo de gramática primero.")
            return
        expresion = self._entrada_expr.text().strip()
        if not expresion:
            QMessageBox.warning(self, "Sin expresión",
                                "Por favor ingrese una expresión objetivo.")
            return

        izquierda = self._radio_izq.isChecked()
        dir_texto = "izquierda" if izquierda else "derecha"

        self._btn_generar.setEnabled(False)
        self._progreso.setVisible(True)
        self._area_pasos.clear()
        self._lienzo_deriv.establecer_arbol(None)
        self._lienzo_ast.establecer_arbol(None)
        self._set_estado(f"Derivando '{expresion}' por la {dir_texto}...", procesando=True)

        self._hilo = HiloDerivacion(self._gramatica, expresion, izquierda)
        self._hilo.terminado.connect(self._al_terminar)
        self._hilo.error.connect(self._al_error)
        self._hilo.start()

    def _al_terminar(self, pasos: list, raiz_deriv, raiz_ast):
        self._progreso.setVisible(False)
        self._btn_generar.setEnabled(True)

        dir_texto = "Izquierda" if self._radio_izq.isChecked() else "Derecha"
        expr = self._entrada_expr.text().strip()

        sep = '=' * 54
        encabezado = f"{sep}\nDerivación por la {dir_texto} de: {expr}\n{sep}\n\n"

        lineas = []
        for i, paso in enumerate(pasos):
            if i == 0:
                lineas.append(f"  Inicio :  {paso}")
            elif i == len(pasos) - 1:
                lineas.append(f"  Paso {i:>2} :  {paso}   ✔ Resultado")
            else:
                lineas.append(f"  Paso {i:>2} :  {paso}")
                lineas.append("           ⇓")

        self._area_pasos.setPlainText(encabezado + '\n'.join(lineas))
        self._lienzo_deriv.establecer_arbol(raiz_deriv)
        self._lienzo_ast.establecer_arbol(raiz_ast)

        self._set_estado(
            f"¡Listo! {len(pasos) - 1} pasos de derivación. "
            f"Cambie de pestaña para ver los árboles.",
            exito=True
        )
        self._tabs.setCurrentIndex(0)

    def _al_error(self, mensaje: str):
        self._progreso.setVisible(False)
        self._btn_generar.setEnabled(True)
        self._set_estado(f"Error: {mensaje}", exito=False)
        QMessageBox.critical(self, "Error de Derivación", mensaje)

    def _limpiar(self):
        self._entrada_expr.clear()
        self._area_pasos.clear()
        self._lienzo_deriv.establecer_arbol(None)
        self._lienzo_ast.establecer_arbol(None)
        self._set_estado("Limpiado. Ingrese una nueva expresión.")

    def _set_estado(self, msg: str, exito=None, procesando=False):
        self._lbl_estado.setText(msg)
        if procesando:
            color = "#f0a500"
        elif exito is True:
            color = "#4aff9e"
        elif exito is False:
            color = "#ff4a4a"
        else:
            color = "#8b949e"
        self._lbl_estado.setStyleSheet(
            f"color: {color}; font-size: 11px; "
            f"font-family: 'Consolas', monospace; padding: 2px 0;"
        )
