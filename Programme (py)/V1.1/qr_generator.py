import tkinter as tk
from tkinter import messagebox
import qrcode
import qrcode.image.svg
import os
import sys


def get_exe_dir():
    """Gibt das Verzeichnis zurück, in dem die EXE gestartet wurde."""
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def generate_qr():
    text = entry.get().strip()
    if not text:
        messagebox.showwarning("Hinweis", "Bitte einen Text eingeben.")
        return

    # Dateiname aus den ersten 20 Zeichen des Textes ableiten
    safe_name = "".join(c for c in text[:20] if c.isalnum() or c in (' ', '-', '_')).strip()
    safe_name = safe_name.replace(' ', '_') or "qrcode"
    filename = f"{safe_name}.svg"
    filepath = os.path.join(get_exe_dir(), filename)

    # QR-Code als SVG generieren
    factory = qrcode.image.svg.SvgPathImage
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_L,  # geringstmögliche Fehlerkorrektur → kleinster Code
        box_size=10,
        border=1,  # minimaler Rand (QR-Spezifikation erlaubt min. 1)
    )
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(image_factory=factory)
    img.save(filepath)

    status_label.config(text=f"✔ Gespeichert: {filename}", fg="#4CAF50")
    messagebox.showinfo("Erfolg", f"QR-Code gespeichert:\n{filepath}")


# ── GUI ──────────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("QR-Code Generator")
root.geometry("480x260")
root.resizable(False, False)
root.configure(bg="#2b2b2b")

# Titel
title_label = tk.Label(
    root, text="QR-Code Generator",
    bg="#2b2b2b", fg="#ffffff",
    font=("Segoe UI", 16, "bold")
)
title_label.pack(pady=(30, 6))

subtitle = tk.Label(
    root, text="Text eingeben → SVG-Datei wird neben der EXE gespeichert",
    bg="#2b2b2b", fg="#9e9e9e",
    font=("Segoe UI", 9)
)
subtitle.pack(pady=(0, 20))

# Eingabefeld
entry_frame = tk.Frame(root, bg="#2b2b2b")
entry_frame.pack(padx=40, fill="x")

entry = tk.Entry(
    entry_frame,
    font=("Segoe UI", 12),
    bg="#3c3f41", fg="#ffffff",
    insertbackground="#ffffff",
    relief="flat",
    bd=0,
    highlightthickness=2,
    highlightbackground="#555555",
    highlightcolor="#7c9fc9"
)
entry.pack(fill="x", ipady=8)
entry.focus()

# Button
btn = tk.Button(
    root,
    text="QR-Code generieren",
    command=generate_qr,
    bg="#4a7fc1", fg="#ffffff",
    activebackground="#5a8fd1", activeforeground="#ffffff",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    bd=0,
    padx=20, pady=8
)
btn.pack(pady=20)

# Enter-Taste auslösen
root.bind("<Return>", lambda e: generate_qr())

# Status
status_label = tk.Label(root, text="", bg="#2b2b2b", fg="#4CAF50", font=("Segoe UI", 9))
status_label.pack()

root.mainloop()