import tkinter as tk
from tkinter import messagebox

def simpan_data():
    data = f"""
Nama Lengkap : {entry_nama.get()}
Tanggal Lahir : {entry_ttl.get()}
Asal Sekolah : {entry_sekolah.get()}
NISN : {entry_nisn.get()}
Nama Ayah : {entry_ayah.get()}
Nama Ibu : {entry_ibu.get()}
No HP : {entry_hp.get()}
Alamat : {text_alamat.get("1.0", tk.END)}
"""
    messagebox.showinfo("Data Tersimpan", data)

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_ttl.delete(0, tk.END)
    entry_sekolah.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_hp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

# Window
root = tk.Tk()
root.title("Data Siswa Baru")
root.geometry("500x600")
root.resizable(False, False)

# Judul
judul = tk.Label(root, text="DATA SISWA BARU", font=("Arial", 16, "bold"))
judul.pack(pady=10)

frame = tk.Frame(root)
frame.pack(padx=20, fill="x")

# Fungsi input
def buat_input(label_text):
    tk.Label(frame, text=label_text).pack(anchor="w")
    entry = tk.Entry(frame)
    entry.pack(fill="x", pady=5)
    return entry

entry_nama = buat_input("Nama Lengkap")
entry_ttl = buat_input("Tanggal Lahir")
entry_sekolah = buat_input("Asal Sekolah")
entry_nisn = buat_input("NISN")
entry_ayah = buat_input("Nama Ayah")
entry_ibu = buat_input("Nama Ibu")
entry_hp = buat_input("Nomor Telepon / HP")

# Alamat
tk.Label(frame, text="Alamat").pack(anchor="w")
text_alamat = tk.Text(frame, height=4)
text_alamat.pack(fill="x", pady=5)

# Tombol
frame_btn = tk.Frame(root)
frame_btn.pack(pady=15)

tk.Button(frame_btn, text="Hapus", width=12, command=hapus_data).pack(side="left", padx=10)
tk.Button(frame_btn, text="Simpan", width=12, command=simpan_data).pack(side="left", padx=10)

root.mainloop()