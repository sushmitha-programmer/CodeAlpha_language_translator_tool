from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Function to translate text
def translate_text():
    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter text.")
        return

    source = source_lang.get()
    target = target_lang.get()

    try:
        translated = GoogleTranslator(source=source, target=target).translate(text)
        output_text.delete("1.0", END)
        output_text.insert(END, translated)
    except Exception as e:
        messagebox.showerror("Error", str(e))

# Main Window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x500")

Label(root, text="Language Translation Tool", font=("Arial", 18, "bold")).pack(pady=10)

Label(root, text="Enter Text").pack()

input_text = Text(root, height=6, width=70)
input_text.pack()

frame = Frame(root)
frame.pack(pady=10)

languages = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

source_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
source_lang.current(0)
source_lang.grid(row=0, column=0, padx=10)

target_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
target_lang.current(1)
target_lang.grid(row=0, column=1, padx=10)

def translate():
    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter text.")
        return

    translated = GoogleTranslator(source=source, target=target).translate(text)

    output_text.delete("1.0", END)
    output_text.insert(END, translated)

Button(root, text="Translate", command=translate, bg="blue", fg="white").pack(pady=10)

Label(root, text="Translated Text").pack()

output_text = Text(root, height=6, width=70)
output_text.pack()

root.mainloop()