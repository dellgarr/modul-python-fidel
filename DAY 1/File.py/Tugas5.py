# Program menentukan kategori usia berdasarkan flowchart

# Meminta input umur dari pengguna
umur = int(input("Masukkan umur Anda: "))

# Logika percabangan untuk menentukan kategori
if umur <= 10:
    kategori = "Anak-anak"
elif umur <= 18:
    kategori = "Remaja"
elif umur <= 35:
    kategori = "Dewasa"
elif umur <= 65:
    kategori = "Parubaya"
else:
    kategori = "Tua"

# Menampilkan hasil
print(f"Kategori usia Anda adalah: {kategori}")
