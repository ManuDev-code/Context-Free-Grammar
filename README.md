# 🌳 Generador de Árboles Sintácticos CFG

**ST0244 — Lenguajes de Programación y Paradigmas de Computación**  
Escuela de Ciencias Aplicadas e Ingeniería — Universidad EAFIT

---

## 👥 Integrantes

| Nombre completo | Programa |
|-----------------|--------|
| *(Mauela Muñoz Luján)* | *(Ingeniería en Sistemas)* |
| *(Jerónimo Restrepo Cardona)* | *(Ingeniería en Sistemas)* |

---

## 🛠️ Detalles Técnicos

| Campo | Valor |
|-------|-------|
| **Lenguaje** | Python 3.11+ |
| **Interfaz gráfica** | PyQt5 5.15.x |
| **Librería de análisis** | NLTK 3.8.x |
| **IDE** | VS Code / PyCharm |
| **Versión de Python** | 3.11 |

---

## 📋 Descripción

Aplicación de escritorio con interfaz gráfica que, dada una **Gramática Libre de Contexto (GLC)** cargada desde un archivo JFLAP `.jff` y una **expresión objetivo**, produce:

1. **Derivación paso a paso** — por la izquierda o por la derecha, seleccionable.
2. **Árbol de Derivación** — árbol visual completo con cada expansión de la gramática.
3. **Árbol Sintáctico Abstracto (AST)** — árbol simplificado que contiene **únicamente** operadores y operandos; los nodos no-terminales intermedios (E, T, F…) desaparecen completamente.

Desarrollado completamente bajo el **paradigma de Programación Orientada a Objetos**.

---

## 🏗️ Estructura del Proyecto

```
proyecto_cfg/
│
├── main.py                          ← Punto de entrada — lanza la app PyQt5
├── requirements.txt                 ← Dependencias de Python
├── README.md
├── expresionEjemplo.jff             ← Archivo de gramática de ejemplo (JFLAP)
│
├── gramatica/
│   ├── Produccion.py                ← Clase: regla de producción A → α
│   ├── Gramatica.py                 ← Clase: GLC completa con todas las reglas
│   └── AnalizadorJFF.py             ← Clase: lee archivo .jff → Gramatica
│
├── derivacion/
│   ├── Derivador.py                 ← Clase abstracta base de derivación
│   ├── DerivadorIzquierda.py        ← Derivación por la izquierda
│   └── DerivadorDerecha.py          ← Derivación por la derecha
│
├── arboles/
│   ├── NodoArbol.py                 ← Clase: nodo del árbol
│   ├── ArbolDerivacion.py           ← Clase: construye árbol de derivación (NLTK)
│   └── ConstructorAST.py            ← Clase: simplifica árbol → AST puro
│
└── interfaz/
    ├── LienzoArbol.py               ← Widget QPainter para dibujar árboles
    ├── HiloDerivacion.py            ← Hilo de trabajo (no bloquea la UI)
    └── VentanaPrincipal.py          ← Ventana principal PyQt5 completa
```

---

## 🚀 Cómo Ejecutar

### 1. Clonar el repositorio

```bash
git clone https://github.com/<usuario>/generador-arboles-cfg.git
cd generador-arboles-cfg
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar

```bash
python main.py
```

---

## 🖥️ Cómo Usar

1. **Cargar gramática** — Clic en `📂 Cargar Archivo de Gramática` y seleccionar un `.jff`.  
   Las reglas de producción aparecen en el panel izquierdo.

2. **Ingresar expresión** — Escribir la expresión en el campo de texto  
   (ejemplos: `a+b*x`, `(5*x)+y`, `a+b`).

3. **Seleccionar tipo de derivación** — Elegir entre:
   - ⬅ **Derivación por la Izquierda** — se expande primero el no-terminal más a la izquierda.
   - ➡ **Derivación por la Derecha** — se expande primero el no-terminal más a la derecha.

4. **Generar** — Clic en `▶ Generar`. Aparecen tres pestañas:
   - `📋 Pasos de Derivación` — lista de formas sentenciales.
   - `🌳 Árbol de Derivación` — árbol visual con scroll.
   - `🔷 AST` — árbol abstracto solo con terminales relevantes.

---

## 📁 Formato del Archivo de Gramática (.jff)

Archivo XML exportado desde [JFLAP](http://www.jflap.org/):

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<structure>
    <type>grammar</type>
    <production>
        <left>E</left>
        <right>E+T</right>
    </production>
    ...
</structure>
```

Gramática del archivo de ejemplo incluido (`expresionEjemplo.jff`):

```
E → E+T | E-T | T
T → T*F | T/F | F
F → (E) | a | b | c | ... | 0 | 1 | ... | 9
```

---

## 🧩 Diseño Orientado a Objetos

| Principio POO | Dónde se aplica |
|---------------|----------------|
| **Encapsulamiento** | Todos los atributos son privados (`_nombre`), expuestos mediante `@property` |
| **Herencia** | `DerivadorIzquierda` y `DerivadorDerecha` heredan de `Derivador` |
| **Abstracción** | `Derivador` define el método abstracto `derivar()`; las subclases lo implementan |
| **Polimorfismo** | Se usa la referencia `Derivador` en el hilo; el comportamiento varía según la subclase |
| **Responsabilidad única** | Cada clase tiene un único propósito: leer, almacenar, derivar, construir árbol o mostrar |

---

## 📦 Dependencias

- **PyQt5** — Framework de interfaz gráfica de escritorio para Python
- **NLTK** — Natural Language Toolkit; proporciona `CFG` y `ChartParser` para el análisis sintáctico

---

## 📝 Licencia

Proyecto académico — Universidad EAFIT, 2026.
