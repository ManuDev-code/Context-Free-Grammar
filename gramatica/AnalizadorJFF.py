import xml.etree.ElementTree as ET
from gramatica.Gramatica import Gramatica
from gramatica.Produccion import Produccion


class AnalizadorJFF:
    """
    Lee un archivo .jff de JFLAP (XML) y construye un objeto Gramatica.

    Formato esperado:
        <structure>
            <type>grammar</type>
            <production>
                <left>E</left>
                <right>E+T</right>
            </production>
            ...
        </structure>
    """

    def __init__(self, ruta: str):
        self._ruta = ruta

    def analizar(self) -> Gramatica:
        gramatica = Gramatica()
        try:
            arbol = ET.parse(self._ruta)
            raiz = arbol.getroot()

            tipo = raiz.find('type')
            if tipo is None or tipo.text.strip().lower() != 'grammar':
                raise ValueError("El archivo .jff no contiene una gramática válida.")

            producciones = raiz.findall('production')
            if not producciones:
                raise ValueError("No se encontraron reglas de producción en el archivo.")

            for elem in producciones:
                izq_e = elem.find('left')
                der_e = elem.find('right')
                if izq_e is None or der_e is None:
                    continue
                izq = izq_e.text.strip() if izq_e.text else ''
                der = der_e.text.strip() if der_e.text else ''
                if izq and der:
                    gramatica.agregar_produccion(Produccion(izq, der))

            gramatica.calcular_terminales()
            return gramatica

        except ET.ParseError as e:
            raise ValueError(f"Error al parsear el XML: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Archivo no encontrado: {self._ruta}")

    @staticmethod
    def es_valido(ruta: str) -> bool:
        try:
            arbol = ET.parse(ruta)
            tipo = arbol.getroot().find('type')
            return tipo is not None and tipo.text.strip().lower() == 'grammar'
        except Exception:
            return False
