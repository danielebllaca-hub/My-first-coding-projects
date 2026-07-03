import tkinter as tk
from tkinter import ttk
from tkinter import PhotoImage

# ---------- TEMA ----------
tema_scuro = True   # parte in dark mode

def cambia_tema():
    global tema_scuro

    if tema_scuro:
        # ---- TEMA CHIARO ----
        root.configure(bg="#d8e2da")
        label_titolo.config(bg="#f2f2f2", fg="black")
        label_risultato.config(bg="#f2f2f2", fg="black")
        tema_btn.config(text="🌙")
        combo.configure(background="#280a4e", foreground="black")
    else:
        # ---- TEMA SCURO ----
        root.configure(bg="#000000")
        label_titolo.config(bg="#121212", fg="white")
        label_risultato.config(bg="#121212", fg="white")
        tema_btn.config(text="☀️")
        combo.configure(background="#3064d6", foreground="white")

    tema_scuro = not tema_scuro

# ---------- LOGICA DI CONVERSIONE ----------
def converti():
    try:
        valore = float(entry_valore.get())
    except ValueError:
        label_risultato.config(text="❌ Inserisci un numero valido")
        return

    scelta = combo.get()

    conversions = {
        "Km → Miglia": valore * 0.621371,
        "EUR → USD": valore * 1.08,
        "Kg → Lb": valore * 2.20462,
        "Massa (kg) → Forza peso (N)": valore * 9.81,
        "Metri → Piedi": valore * 3.28084,
        "Litri → Galloni": valore * 0.264172,
    }

    risultato = conversions.get(scelta)
    if risultato is not None:
        unit = ["miglia", "$", "lb", "N", "ft", "gal"]
        label_risultato.config(text=f"✅ {valore} → {risultato:.3f}")
    else:
        label_risultato.config(text="⚠️ Seleziona una conversione valida")


# ---------- FINESTRA ----------
root = tk.Tk()
root.title("Convertitore di unità")
root.geometry("460x390")
root.resizable(False, False)

# 📌 CARICA ICONA DEL PROGRAMMA
try:
    root.iconbitmap("icon.ico")
except:
    print("⚠️ Icona non trovata: assicurati che 'icon.ico' sia nella stessa cartella.")

# ---------- STILE DARK MODE ----------
style = ttk.Style()
style.theme_use("clam")

style.configure("TCombobox",
                fieldbackground="#1f1f1f",
                background="#2a2a2a",
                foreground="white",
                padding=5,
                font=("Segoe UI", 12, "bold"))

style.configure("TButton",
                font=("Segoe UI", 12),
                background="#444",
                foreground="white",
                padding=6)

root.configure(bg="#121212")

# ---------- UI ----------
label_titolo = tk.Label(root,
                        text="🌙 Super Convertitore PRO 🌙",
                        font=("Segoe UI", 20, "bold"),
                        fg="white",
                        bg="#121212")
label_titolo.pack(pady=20)

combo = ttk.Combobox(root, values=[
    "Km → Miglia",
    "EUR → USD",
    "Kg → Lb",
    "Massa (kg) → Forza peso (N)",
    "Metri → Piedi",
    "Litri → Galloni"
])
combo.pack(pady=10)
combo.set("Scegli una conversione")

entry_valore = tk.Entry(root, font=("Segoe UI", 14), justify="center")
entry_valore.pack(pady=15, ipady=5, ipadx=5)

btn_converti = ttk.Button(root, text="CONVERTI 🚀", command=converti)
btn_converti.pack(pady=10)

label_risultato = tk.Label(root,
                           text="",
                           font=("Segoe UI", 14, "bold"),
                           fg="white",
                           bg="#121212")
label_risultato.pack(pady=10)

# BOTTONCINO SWITCH TEMA 🌗
tema_btn = tk.Button(root,
                     text="☀️",
                     font=("Segoe UI", 12),
                     command=cambia_tema,
                     bg="#444",
                     fg="white")
tema_btn.pack(pady=10)

root.mainloop()