# Program menghitung gaji bersih berdasarkan flowchart

# Menggunakan fungsi utama untuk organisasi kode yang baik
def hitung_gaji():
    # Input Nama dan Gaji Pokok dari pengguna
    nama = input("Masukkan Nama: ")
    gaji_pokok = float(input("Masukkan Gaji Pokok: ")) # Menggunakan float untuk nilai mata uang

    # 1. Hitung Tunjangan (20% dari Gaji Pokok)
    tunjangan = 0.20 * gaji_pokok

    # 2. Hitung Pajak (15% dari (Gaji Pokok + Tunjangan))
    pajak = 0.15 * (gaji_pokok + tunjangan)

    # 3. Hitung Gaji Bersih (Gaji Pokok + Tunjangan - Pajak)
    gaji_bersih = gaji_pokok + tunjangan - pajak

    # Output Nama, Gaji Pokok, dan Gaji Bersih
    print("\n--- Rincian Gaji ---")
    print(f"Nama Karyawan: {nama}")
    print(f"Gaji Pokok: Rp {gaji_pokok:,.2f}")
    print(f"Gaji Bersih: Rp {gaji_bersih:,.2f}")
    print("----------------------")

# Menjalankan fungsi
if __name__ == "__main__":
    hitung_gaji()
    