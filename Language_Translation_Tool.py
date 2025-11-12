# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 11:42:58 2025

@author: seema
"""

# pip install deep-translator pyttsx3 pyperclip

# -------------------------------
# Language Translation Tool (Fixed & Spyder Compatible)
# -------------------------------

import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyttsx3
import pyperclip

# Initialize text-to-speech engine
engine = pyttsx3.init()

# -------------------------------
# Language Dictionary (name → code)
# -------------------------------
language_dict = {
    "english": "en",
    "hindi": "hi",
    "french": "fr",
    "spanish": "es",
    "german": "de",
    "tamil": "ta",
    "japanese": "ja",
    "chinese (simplified)": "zh-CN",
    "korean": "ko",
    "italian": "it"
}

languages_list = list(language_dict.keys())

# -------------------------------
# Functions
# -------------------------------

def translate_text():
    try:
        src_lang = language_dict[source_lang_combo.get().lower()]
        dest_lang = language_dict[target_lang_combo.get().lower()]
        input_text = source_text.get("1.0", tk.END).strip()

        if not input_text:
            messagebox.showwarning("Warning", "Please enter some text to translate.")
            return

        translated = GoogleTranslator(source=src_lang, target=dest_lang).translate(input_text)
        translated_text.delete("1.0", tk.END)
        translated_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", f"Translation failed!\n\n{e}")

def copy_text():
    text = translated_text.get("1.0", tk.END).strip()
    if text:
        pyperclip.copy(text)
        messagebox.showinfo("Copied", "Translated text copied to clipboard!")

def speak_text():
    text = translated_text.get("1.0", tk.END).strip()
    if text:
        engine.say(text)
        engine.runAndWait()
    else:
        messagebox.showwarning("Warning", "No translated text to speak!")

# -------------------------------
# UI Design
# -------------------------------

root = tk.Tk()
root.title("🌐 Language Translation Tool")
root.geometry("800x500")
root.resizable(False, False)
root.config(bg="#e8f0fe")

# Title label
title = tk.Label(root, text="🌐 Language Translation Tool", font=("Arial", 18, "bold"),
                 bg="#e8f0fe", fg="#1a73e8")
title.pack(pady=10)

# Frame for input languages
frame1 = tk.Frame(root, bg="#e8f0fe")
frame1.pack(pady=10)

# Source Language
tk.Label(frame1, text="Source Language:", font=("Arial", 12), bg="#e8f0fe").grid(row=0, column=0, padx=10)
source_lang_combo = ttk.Combobox(frame1, values=languages_list, width=25)
source_lang_combo.grid(row=0, column=1, padx=10)
source_lang_combo.set("english")

# Target Language
tk.Label(frame1, text="Target Language:", font=("Arial", 12), bg="#e8f0fe").grid(row=0, column=2, padx=10)
target_lang_combo = ttk.Combobox(frame1, values=languages_list, width=25)
target_lang_combo.grid(row=0, column=3, padx=10)
target_lang_combo.set("hindi")

# Text input area
source_text = tk.Text(root, height=8, width=80, font=("Arial", 12))
source_text.pack(pady=10)
source_text.insert(tk.END, "Enter text here...")

# Translate button
translate_btn = tk.Button(root, text="Translate", command=translate_text, bg="#1a73e8", fg="white",
                          font=("Arial", 12, "bold"), width=15)
translate_btn.pack(pady=10)

# Translated text area
translated_text = tk.Text(root, height=8, width=80, font=("Arial", 12))
translated_text.pack(pady=10)

# Buttons for copy and TTS
btn_frame = tk.Frame(root, bg="#e8f0fe")
btn_frame.pack(pady=5)

copy_btn = tk.Button(btn_frame, text="Copy Text", command=copy_text, bg="#34a853", fg="white",
                     font=("Arial", 11, "bold"), width=12)
copy_btn.grid(row=0, column=0, padx=10)

speak_btn = tk.Button(btn_frame, text="Speak", command=speak_text, bg="#fbbc05", fg="black",
                      font=("Arial", 11, "bold"), width=12)
speak_btn.grid(row=0, column=1, padx=10)

# -------------------------------
# Run App
# -------------------------------
root.mainloop()


