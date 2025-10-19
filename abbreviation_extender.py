import tkinter as tk
from tkinter import messagebox

# Abbreviation Dictionary
abbr_dict = {
    "LOL": "Laugh Out Loud",
    "ASAP": "As Soon As Possible",
    "NLP": "Natural Language Processing",
    "BTW": "By The Way",
    "DIY": "Do It Yourself",
    "IDK": "I Don't Know",
    "OMG": "Oh My God",
    "BRB": "Be Right Back",
    "FYI": "For Your Information",
    "CN": "Computer Networks",
    "BE": "Bachaelor of engineering"

}

# Expand single abbreviation
def expand_abbreviation():
    abbr = entry.get().strip().upper()
    expansion = abbr_dict.get(abbr, "Expansion not found")
    messagebox.showinfo("Result", f"{abbr} → {expansion}")

# Expand abbreviations in a sentence
def expand_sentence():
    sentence = entry_sentence.get().strip().split()
    expanded_sentence = []
    for word in sentence:
        expanded_sentence.append(abbr_dict.get(word.upper(), word))
    expanded_sentence = " ".join(expanded_sentence)
    messagebox.showinfo("Expanded Sentence", expanded_sentence)

# GUI Setup
root = tk.Tk()
root.title("Abbreviation Expander")
root.geometry("500x350")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="Abbreviation Expander", font=("Arial", 18, "bold"), bg="#f0f0f0")
title_label.pack(pady=15)

# Input 1: Single abbreviation
label1 = tk.Label(root, text="Enter Abbreviation:", font=("Arial", 14), bg="#f0f0f0")
label1.pack(pady=5)

entry = tk.Entry(root, font=("Arial", 14), width=25)
entry.pack(pady=5)

button1 = tk.Button(root, text="Expand Abbreviation", command=expand_abbreviation, font=("Arial", 12), bg="lightblue")
button1.pack(pady=10)

# Input 2: Sentence
label2 = tk.Label(root, text="Enter Sentence with Abbreviations:", font=("Arial", 14), bg="#f0f0f0")
label2.pack(pady=5)

entry_sentence = tk.Entry(root, font=("Arial", 14), width=40)
entry_sentence.pack(pady=5)

button2 = tk.Button(root, text="Expand Sentence", command=expand_sentence, font=("Arial", 12), bg="lightgreen")
button2.pack(pady=10)

root.mainloop()
