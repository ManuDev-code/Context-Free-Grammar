import sys
import os

# Asegurar que la raíz del proyecto esté en el path de Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from interfaz.VentanaPrincipal import VentanaPrincipal


def main():
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    app.setApplicationName("Generador de Árboles Sintácticos CFG")
    app.setOrganizationName("Universidad EAFIT")

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
