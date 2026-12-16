import tkinter as tk

# Fungsi untuk memasukkan angka/operator ke layar
def click(event):
    current = entry.get()
    text = event.widget.cget("text")
    
    if text == "=":
        try:
            # Mengganti simbol x dan ÷ agar bisa dihitung oleh python
            expression = current.replace("x", "*").replace("÷", "/")
            result = str(eval(expression))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, text)

# Membuat jendela utama
root = tk.Tk()
root.geometry("300x450")
root.title("Kalkulator dhela")
root.config(bg="#ffc0cb") # Background pink muda
root.resizable(False, False)

# Kotak layar kalkulator (Entry)
entry = tk.Entry(root, font=("Arial", 24), bg="#fff0f5", fg="#d1477a", borderwidth=0, justify="right")
entry.pack(padx=20, pady=20, fill=tk.X, ipady=10)

# Frame untuk tombol-tombol
buttons_frame = tk.Frame(root, bg="#ffc0cb")
buttons_frame.pack()

# Daftar tombol kalkulator
buttons = [
    ["C", "÷", "x", "-"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", "="],
    ["1", "2", "3", "0"],
    [".", "00"]
]

# Membuat tombol secara otomatis dengan looping
for row in buttons:
    row_frame = tk.Frame(buttons_frame, bg="#ffc0cb")
    row_frame.pack(side=tk.TOP, pady=5)
    for btn_text in row:
        # Menyesuaikan warna tombol khusus untuk tombol "=" atau operator
        if btn_text in ["=", "+", "-", "x", "÷", "C"]:
            bg_color = "#ff69b4" # Pink lebih gelap/cerah
            fg_color = "#ffffff"
        else:
            bg_color = "#ffe4e1" # Pink pastel sangat muda
            fg_color = "#555555"
            
        btn = tk.Button(row_frame, text=btn_text, font=("Arial", 16, "bold"), width=4, height=2, 
                        bg=bg_color, fg=fg_color, relief=tk.FLAT, activebackground="#ffb6c1")
        btn.pack(side=tk.LEFT, padx=5)
        btn.bind("<Button-1>", click)

# Menjalankan aplikasi
root.mainloop()