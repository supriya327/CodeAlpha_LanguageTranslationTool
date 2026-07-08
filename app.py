import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Language dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text to translate.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(source=source, target=target).translate(text)
        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state="disabled")
        status.config(text="Translation Successful ✔", fg="green")
    except Exception:
        messagebox.showerror("Error", "Translation failed. Please check your internet connection.")

def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")
    status.config(text="")

def copy_text():
    text = output_text.get("1.0", tk.END).strip()
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", "Translated text copied to clipboard.")

def swap_languages():
    s = source_lang.get()
    t = target_lang.get()
    source_lang.set(t)
    target_lang.set(s)

root = tk.Tk()
root.title("CodeAlpha - Language Translation Tool")
root.geometry("700x600")
root.configure(bg="#f0f8ff")

title = tk.Label(
    root,
    text="🌍 Language Translation Tool",
    font=("Arial", 20, "bold"),
    bg="#f0f8ff",
    fg="#003366"
)
title.pack(pady=10)

tk.Label(root, text="Enter Text", font=("Arial", 12, "bold"), bg="#f0f8ff").pack()

input_text = tk.Text(root, height=6, width=70, font=("Arial", 11))
input_text.pack(pady=5)

frame = tk.Frame(root, bg="#f0f8ff")
frame.pack(pady=10)

tk.Label(frame, text="Source", bg="#f0f8ff").grid(row=0, column=0)

source_lang = ttk.Combobox(frame, values=list(languages.keys()), width=18)
source_lang.grid(row=1, column=0, padx=10)
source_lang.set("English")

tk.Label(frame, text="Target", bg="#f0f8ff").grid(row=0, column=1)

target_lang = ttk.Combobox(frame, values=list(languages.keys()), width=18)
target_lang.grid(row=1, column=1, padx=10)
target_lang.set("Hindi")

swap_btn = tk.Button(frame, text="⇄ Swap", command=swap_languages)
swap_btn.grid(row=1, column=2, padx=10)

button_frame = tk.Frame(root, bg="#f0f8ff")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Translate", width=15, bg="#4CAF50", fg="white",
          command=translate_text).grid(row=0, column=0, padx=10)

tk.Button(button_frame, text="Clear", width=15, bg="#f44336", fg="white",
          command=clear_text).grid(row=0, column=1, padx=10)

tk.Button(button_frame, text="Copy", width=15, bg="#2196F3", fg="white",
          command=copy_text).grid(row=0, column=2, padx=10)

tk.Label(root, text="Translated Text", font=("Arial", 12, "bold"),
         bg="#f0f8ff").pack()

output_text = tk.Text(root, height=6, width=70, font=("Arial", 11))
output_text.pack(pady=5)
output_text.config(state="disabled")

status = tk.Label(root, text="", bg="#f0f8ff", font=("Arial", 11))
status.pack(pady=5)

footer = tk.Label(
    root,
    text="Developed by Supriya | CodeAlpha AI Internship Task 1",
    bg="#f0f8ff",
    fg="gray"
)
footer.pack(side="bottom", pady=10)

root.mainloop()