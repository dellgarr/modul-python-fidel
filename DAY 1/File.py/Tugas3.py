while True:
    # Input nilai siswa
    nilai_siswa = int(input("Masukkan nilai siswa: "))

    # Cek apakah nilai siswa >= 75
    if nilai_siswa >= 75:
        print("Tuntas")
        break  # Keluar dari loop jika tuntas
    else:
        print("Tidak Tuntas")
        # Input mengulang
        mengulang = input("Input mengulang (Ya/Tidak): ")
        if mengulang.lower() != "ya":
            break  # Keluar dari loop jika tidak ingin mengulang
