# LanguageBot (Frasseando)

Aplicación de escritorio en Python con interfaz gráfica (`tkinter`) para practicar vocabulario de español a inglés, traducir palabras o frases desde español a múltiples idiomas y repasar las palabras en las que te equivocaste durante la sesión.

## Características

* **Práctica de vocabulario:** Muestra palabras aleatorias en español (`hola`, `adios`, `por favor`, `gracias`, `perro`, `gato`, `manzana`, `libro`, `agua`, `amigo`) para responder su traducción en inglés.
* **Traducción de palabras y frases:** Traduce texto del español (`es`) al código de idioma elegido (por ejemplo, `fr`, `en`, `de`, `ja`) consultando los idiomas disponibles en `googletrans`.
* **Repaso de errores:** Guarda las palabras respondidas incorrectamente durante la ejecución actual para consultarlas después.
* **Interfaz gráfica sencilla:** Ventanas interactivas construidas con `tkinter` y `messagebox`.

## Requisitos

* Python 3.x
* `tkinter` (incluido normalmente con la instalación estándar de Python)
* `googletrans`

Instalación de la dependencia externa:

```bash
pip install googletrans==4.0.0-rc1
