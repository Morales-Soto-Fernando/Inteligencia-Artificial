"Morales Soto Fernando"
import tkinter as tk
from tkinter import messagebox
import random
from googletrans import Translator, LANGUAGES

# Clase original del chatbot
class LanguageBot:
    def __init__(self):
        self.vocabulary = {
            'hola': 'hello',
            'adios': 'goodbye',
            'por favor': 'please',
            'gracias': 'thank you',
            'perro': 'dog',
            'gato': 'cat',
            'manzana': 'apple',
            'libro': 'book',
            'agua': 'water',
            'amigo': 'friend'
        }
        self.translator = Translator()
        self.incorrect_answers = []

    def ask_question(self):
        word = random.choice(list(self.vocabulary.keys()))
        correct_answer = self.vocabulary[word]
        return word, correct_answer

    def translate_word(self, word_to_translate, target_language):
        # Configurar el idioma de origen como español (es)
        if target_language in LANGUAGES:
            translated_word = self.translator.translate(word_to_translate, src='es', dest=target_language).text
            return translated_word, LANGUAGES[target_language]
        else:
            return None, None

    def review_incorrect_answers(self):
        return [(word, self.vocabulary[word]) for word in self.incorrect_answers]

# Clase para la interfaz gráfica
class LanguageBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("LanguageBot - Aprendizaje de idiomas")
        self.root.configure(bg="#D8E6FA")  # Azul claro
        self.text_color = "#003366"  # Azul oscuro

        self.bot = LanguageBot()

        # Crear widgets
        self.label = tk.Label(root, text="¡Bienvenido a Frasseando!", font=("Arial", 16), bg="#D8E6FA", fg=self.text_color)
        self.label.pack(pady=10)

        self.practice_button = tk.Button(root, text="Practicar vocabulario", command=self.practice, width=30, bg="#A4C2F4", fg=self.text_color)
        self.practice_button.pack(pady=5)

        self.translate_button = tk.Button(root, text="Traducir palabra o frase", command=self.translate, width=30, bg="#A4C2F4", fg=self.text_color)
        self.translate_button.pack(pady=5)

        self.review_button = tk.Button(root, text="Revisar respuestas incorrectas", command=self.review, width=30, bg="#A4C2F4", fg=self.text_color)
        self.review_button.pack(pady=5)

        self.quit_button = tk.Button(root, text="Salir", command=root.quit, width=30, bg="#A4C2F4", fg=self.text_color)
        self.quit_button.pack(pady=5)

    def practice(self):
        def check_answer():
            user_answer = entry.get().lower()
            if user_answer == correct_answer:
                messagebox.showinfo("Resultado", "¡Correcto! Buen trabajo.")
            else:
                messagebox.showerror("Resultado", f"Incorrecto. La respuesta correcta es: {correct_answer}")
                self.bot.incorrect_answers.append(word)
            practice_window.destroy()

        word, correct_answer = self.bot.ask_question()

        practice_window = tk.Toplevel(self.root)
        practice_window.title("Practicar vocabulario")
        practice_window.configure(bg="#D8E6FA")

        question_label = tk.Label(practice_window, text=f"¿Cómo se dice '{word}' en inglés?", font=("Arial", 12), bg="#D8E6FA", fg=self.text_color)
        question_label.pack(pady=10)

        entry = tk.Entry(practice_window, font=("Arial", 12))
        entry.pack(pady=5)

        submit_button = tk.Button(practice_window, text="Responder", command=check_answer, bg="#A4C2F4", fg=self.text_color)
        submit_button.pack(pady=10)

    def translate(self):
        def perform_translation():
            word_to_translate = entry.get()
            target_language = lang_entry.get().lower()
            translated_word, language_name = self.bot.translate_word(word_to_translate, target_language)
            if translated_word:
                messagebox.showinfo("Traducción", f"La traducción de '{word_to_translate}' al {language_name} es: '{translated_word}'")
            else:
                messagebox.showerror("Error", "El código de idioma no es válido. Intenta de nuevo.")

        translate_window = tk.Toplevel(self.root)
        translate_window.title("Traducir palabra o frase")
        translate_window.configure(bg="#D8E6FA")

        instruction_label = tk.Label(translate_window, text="Introduce una palabra o frase en español para traducir:", font=("Arial", 12), bg="#D8E6FA", fg=self.text_color)
        instruction_label.pack(pady=10)

        entry = tk.Entry(translate_window, font=("Arial", 12))
        entry.pack(pady=5)

        lang_label = tk.Label(translate_window, text="Introduce el código del idioma de destino (ej. 'fr' para francés):", font=("Arial", 12), bg="#D8E6FA", fg=self.text_color)
        lang_label.pack(pady=10)

        lang_entry = tk.Entry(translate_window, font=("Arial", 12))
        lang_entry.pack(pady=5)

        # Mostrar idiomas disponibles
        available_langs_label = tk.Label(translate_window, text="Idiomas disponibles:", font=("Arial", 12, "bold"), bg="#D8E6FA", fg=self.text_color)
        available_langs_label.pack(pady=5)

        langs_text = "\n".join([f"{code}: {language}" for code, language in LANGUAGES.items()])
        langs_display = tk.Text(translate_window, height=15, width=50, bg="#D8E6FA", fg=self.text_color, wrap=tk.WORD)
        langs_display.insert(tk.END, langs_text)
        langs_display.configure(state='disabled')  # Hacer el texto solo lectura
        langs_display.pack(pady=5)

        translate_button = tk.Button(translate_window, text="Traducir", command=perform_translation, bg="#A4C2F4", fg=self.text_color)
        translate_button.pack(pady=10)

    def review(self):
        review_window = tk.Toplevel(self.root)
        review_window.title("Revisar respuestas incorrectas")
        review_window.configure(bg="#D8E6FA")

        incorrect_answers = self.bot.review_incorrect_answers()
        if incorrect_answers:
            review_label = tk.Label(review_window, text="Palabras incorrectas:", font=("Arial", 12), bg="#D8E6FA", fg=self.text_color)
            review_label.pack(pady=10)

            for word, translation in incorrect_answers:
                word_label = tk.Label(review_window, text=f"{word} -> {translation}", font=("Arial", 12), bg="#D8E6FA", fg=self.text_color)
                word_label.pack(pady=2)
        else:
            no_errors_label = tk.Label(review_window, text="¡No tienes respuestas incorrectas hasta ahora!", font=("Arial", 12), bg="#D8E6FA", fg=self.text_color)
            no_errors_label.pack(pady=10)

# Iniciar la aplicación gráfica
if __name__ == "__main__":
    root = tk.Tk()
    app = LanguageBotGUI(root)
    root.mainloop()

