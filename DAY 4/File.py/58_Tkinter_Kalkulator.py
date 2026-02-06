import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# Init
window = tk.Tk()
window.configure(bg="white")
# Mengubah ukuran window agar muat semua komponen
window.geometry("400x350")
window.resizable(False, False)
window.title("Aplikasi Gabungan")

# Variabel
NAMA_DEPAN = tk.StringVar()
NAMA_BELAKANG = tk.StringVar()

# Fungsi hitung (diperbaiki agar variabel global bisa diakses)
def hitung():
    try:
        # Mengakses variabel global yang dideklarasikan di luar fungsi
        angka1 = float(angka1_entry.get())
        angka2 = float(angka2_entry.get())
        operator = operator_combobox.get()

        if operator == "+":
            hasil = angka1 + angka2
        elif operator == "-":
            hasil = angka1 - angka2
        elif operator == "*":
            hasil = angka1 * angka2
        elif operator == "/":
            hasil = angka1 / angka2
        else:
            hasil = "Operator tidak valid"

        hasil_label.config(text=f"Hasil: {str(hasil)}")
    except ValueError:
        showinfo(title="Error Input", message="Masukkan angka yang valid untuk perhitungan.")
    except ZeroDivisionError:
        showinfo(title="Error Perhitungan", message="Tidak bisa membagi dengan nol.")


# Fungsi sapa
def tombol_click():
    pesan = f"Hello {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Have nice day"
    showinfo(title="Hi", message=pesan)

# frame input utama (semua widget akan menggunakan grid di sini)
input_frame = ttk.Frame(window)
# Menggunakan pack untuk menempatkan frame utama di window
input_frame.pack(padx=10, pady=10, fill="both", expand=True) 

# ==================================================
# Bagian Kalkulator (Menggunakan Grid)
# ==================================================
# Catatan: Semua komponen di dalam input_frame sekarang menggunakan .grid()

# Entry angka 1
angka1_label = ttk.Label(input_frame, text="Angka 1:")
# padx/pady ditambahkan untuk estetika
angka1_label.grid(row=0, column=0, sticky="W", padx=5, pady=5) 
angka1_entry = ttk.Entry(input_frame)
angka1_entry.grid(row=0, column=1, padx=5, pady=5)

# Entry angka 2
angka2_label = ttk.Label(input_frame, text="Angka 2:")
angka2_label.grid(row=1, column=0, sticky="W", padx=5, pady=5)
angka2_entry = ttk.Entry(input_frame)
angka2_entry.grid(row=1, column=1, padx=5, pady=5)

# Combobox operator
operator_label = ttk.Label(input_frame, text="Operator:")
operator_label.grid(row=2, column=0, sticky="W", padx=5, pady=5)
operator_combobox = ttk.Combobox(input_frame, values=["+", "-", "*", "/"])
operator_combobox.grid(row=2, column=1, padx=5, pady=5)
operator_combobox.set('+') # Default value

# Tombol Hitung
# columnspan=2 agar tombol membentang 2 kolom
hitung_button = ttk.Button(input_frame, text="Hitung", command=hitung)
hitung_button.grid(row=3, column=0, columnspan=2, pady=10, padx=5, sticky="WE")

# Label hasil
hasil_label = ttk.Label(input_frame, text="Hasil: ")
hasil_label.grid(row=4, column=0, columnspan=2, pady=5, padx=5, sticky="WE")

# ==================================================
# Bagian Sapa (Diubah Menggunakan Grid)
# Dimulai dari row 5
# ==================================================

ttk.Separator(input_frame, orient='horizontal').grid(row=5, columnspan=2, sticky="ew", pady=10)

# 1. Label nama depan
nama_depan_label = ttk.Label(input_frame, text="Nama Depan:")
nama_depan_label.grid(row=6, column=0, sticky="W", padx=5, pady=5)
# 2. entry nama depan
nama_depan_entry = ttk.Entry(input_frame, textvariable=NAMA_DEPAN)
nama_depan_entry.grid(row=6, column=1, padx=5, pady=5)
# 3. Label nama belakang
nama_belakang_label = ttk.Label(input_frame, text="Nama Belakang:")
nama_belakang_label.grid(row=7, column=0, sticky="W", padx=5, pady=5)
# 4. entry nama belakang
nama_belakang_entry = ttk.Entry(input_frame, textvariable=NAMA_BELAKANG)
nama_belakang_entry.grid(row=7, column=1, padx=5, pady=5)

# 5. tombol Sapa
tombol = ttk.Button(input_frame, text="Sapa!", command=tombol_click)
tombol.grid(row=8, column=0, columnspan=2, pady=10, padx=5, sticky="WE")


# Akhir Kode
window.mainloop()
