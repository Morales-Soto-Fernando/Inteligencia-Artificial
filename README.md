# Chatbot de práctica de lenguaje

Esta aplicación fue desarrollada en Python con interfaz gráfica (`tkinter`) para practicar vocabulario básico de español a inglés, traducir palabras o frases a distintos idiomas y consultar las palabras respondidas de forma incorrecta.

## Funciones principales

* **Práctica de vocabulario:** Selecciona de manera aleatoria una palabra en español de un diccionario base (`hola`, `adios`, `por favor`, `gracias`, `perro`, `gato`, `manzana`, `libro`, `agua`, `amigo`) y solicita su traducción al inglés.
* **Traducción de palabras y frases:** Permite ingresar un texto en español y un código de idioma destino (por ejemplo, `fr`, `en`, `de`, `ja`) para obtener la traducción mediante `googletrans`, mostrando la lista de idiomas soportados en la misma ventana.
* **Revisión de respuestas incorrectas:** Registra las palabras en las que se cometió un error durante la sesión para mostrarlas después junto con su traducción correspondiente.
* **Interfaz gráfica:** Organiza las acciones en ventanas secundarias con campos de entrada, botones y cuadros de diálogo (`messagebox`).

## Requisitos

* Python 3.x
* `tkinter` 
* `googletrans`

Instalación de dependencias:

```bash
pip install googletrans==4.0.0-rc1
