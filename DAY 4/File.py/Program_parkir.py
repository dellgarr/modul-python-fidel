import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import math

# Konfigurasi biaya per jam
BIAYA_PER_JAM = 2000
FORMAT_WAKTU = "%Y-%m-%d %H:%M"

def hitung_biaya():
    """Menghitung biaya parkir berdasarkan waktu masuk dan keluar."""
    try:
        waktu_masuk_str = entry_masuk.get()
        waktu_keluar_str = entry_keluar.get()
        
        waktu_masuk = datetime.strptime(waktu_masuk_str, FORMAT_WAKTU)
        waktu_keluar = datetime.strptime(waktu_keluar_str, FORMAT_WAKTU)

        durasi = waktu_keluar - waktu_masuk
        durasi_jam = math.ceil(durasi.total_seconds() / 3600)
        
        if durasi_jam < 0:
            messagebox.showerror("Kesalahan", "Waktu keluar harus lebih lambat dari waktu masuk.")
            return

        biaya = durasi_jam * BIAYA_PER_JAM
        
        # Update field biaya
        entry_biaya.config(state=tk.NORMAL)
        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, f'{biaya:,.0f}')
        entry_biaya.config(state=tk.DISABLED)

    except ValueError:
        messagebox.showerror("Kesalahan", f"Format waktu salah. Gunakan format {FORMAT_WAKTU}")
    except Exception as e:
        messagebox.showerror("Kesalahan", f"Terjadi kesalahan: {e}")

def cari_nopol():
    messagebox.showinfo("Info", "Fungsi pencarian belum diimplementasikan.")

# --- Setup Jendela Utama ---
root = tk.Tk()
root.title("2. Program Parkir (Tkinter)")
root.geometry("650x450")

# --- Layout Utama menggunakan Frame ---
frame_main = ttk.Frame(root, padding="10")
frame_main.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# Judul Aplikasi
ttk.Label(frame_main, text="Aplikasi Parkir Kelompok 6", font=("Helvetica", 18, "bold")).grid(row=0, column=0, columnspan=3, pady=(0, 20), sticky=tk.W)

# --- Kolom Kiri (Input) ---
frame_left = ttk.Frame(frame_main, padding="10")
frame_left.grid(row=1, column=0, sticky=(tk.N, tk.W, tk.E))

ttk.Label(frame_left, text="Cari NoPol").grid(row=0, column=0, sticky=tk.W)
entry_search = ttk.Entry(frame_left, width=15)
entry_search.grid(row=0, column=1, padx=5)
ttk.Button(frame_left, text="Cari", command=cari_nopol).grid(row=0, column=2)

ttk.Label(frame_left, text="No Plat Polisi").grid(row=1, column=0, sticky=tk.W, pady=5)
entry_nopol = ttk.Entry(frame_left, width=15)
entry_nopol.grid(row=1, column=1, columnspan=2, sticky=tk.W, padx=5)

ttk.Label(frame_left, text="Waktu Masuk", width=15).grid(row=2, column=0, sticky=tk.W, pady=5)
entry_masuk = ttk.Entry(frame_left, width=20)
entry_masuk.grid(row=2, column=1, columnspan=2, sticky=tk.W, padx=5)
entry_masuk.insert(0, datetime.now().strftime(FORMAT_WAKTU))

ttk.Label(frame_left, text="Waktu Keluar", width=15).grid(row=3, column=0, sticky=tk.W, pady=5)
entry_keluar = ttk.Entry(frame_left, width=20)
entry_keluar.grid(row=3, column=1, columnspan=2, sticky=tk.W, padx=5)
entry_keluar.insert(0, datetime.now().strftime(FORMAT_WAKTU))

ttk.Label(frame_left, text="Biaya", width=15).grid(row=4, column=0, sticky=tk.W, pady=5)
entry_biaya = ttk.Entry(frame_left, width=20, state=tk.DISABLED)
entry_biaya.grid(row=4, column=1, sticky=tk.W, padx=5)
entry_biaya.insert(0, '0')
ttk.Button(frame_left, text="Hitung", command=hitung_biaya).grid(row=4, column=2, sticky=tk.W)

# --- Kolom Kanan (Biaya) ---
frame_right = ttk.Frame(frame_main, padding="10")
frame_right.grid(row=1, column=2, sticky=(tk.N, tk.E))

ttk.Label(frame_right, text="Biaya Per Jam", font=("Helvetica", 16)).grid(row=0, column=0, sticky=tk.E)
ttk.Label(frame_right, text=f'Rp. {BIAYA_PER_JAM:,.0f}', font=("Helvetica", 24, "bold"), foreground='red').grid(row=1, column=0, sticky=tk.E)

# --- Separator Horizontal ---
ttk.Separator(frame_main, orient='horizontal').grid(row=2, column=0, columnspan=3, sticky='ew', pady=10)

# --- List Pelanggan (Menggunakan Treeview untuk tampilan tabel) ---
# List Terakhir Keluar (Placeholder UI)
ttk.Label(frame_main, text='List Pelanggan Urut Terakhir Keluar', font=("Helvetica", 14)).grid(row=3, column=0, columnspan=3, sticky=tk.W, pady=(0, 5))
tree_keluar = ttk.Treeview(frame_main, columns=("NoPol", "Masuk", "Keluar", "Biaya"), show="headings", height=5)
tree_keluar.heading("NoPol", text="No Plat Polisi")
tree_keluar.heading("Masuk", text="Masuk")
tree_keluar.heading("Keluar", text="Keluar")
tree_keluar.heading("Biaya", text="Biaya")
tree_keluar.column("NoPol", width=120)
tree_keluar.column("Masuk", width=150)
tree_keluar.column("Keluar", width=150)
tree_keluar.column("Biaya", width=80, anchor=tk.E)
tree_keluar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))

# List Banyak Bayar (Placeholder UI)
ttk.Label(frame_main, text='List Pelanggan Banyak Bayar', font=("Helvetica", 14)).grid(row=5, column=0, columnspan=3, sticky=tk.W, pady=(0, 5))
tree_bayar = ttk.Treeview(frame_main, columns=("NoPol", "Masuk", "Keluar", "Biaya"), show="headings", height=5)
tree_bayar.heading("NoPol", text="No Plat Polisi")
tree_bayar.heading("Masuk", text="Masuk")
tree_bayar.heading("Keluar", text="Keluar")
tree_bayar.heading("Biaya", text="Biaya")
tree_bayar.column("NoPol", width=120)
tree_bayar.column("Masuk", width=150)
tree_bayar.column("Keluar", width=150)
tree_bayar.column("Biaya", width=80, anchor=tk.E)
tree_bayar.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E))


# --- Jalankan aplikasi ---
root.mainloop()