n = int(input("Masukkan jumlah baris: "))

for i in range(1, n + 1):
    # spasi kiri supaya rata tengah
    for s in range(n - i):
        print(" ", end="")
    # bintang sesuai nomor baris
    for j in range(i):
        print("* ", end="")
    print()
