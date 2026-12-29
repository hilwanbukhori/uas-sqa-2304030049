from calculator import tambah, kurang, kali, bagi


def main():
    print("=== PROGRAM KALKULATOR ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")

    pilihan = input("Pilih operasi (1-4): ")

    if pilihan not in ("1", "2", "3", "4"):
        print("Kesalahan: Pilihan operasi tidak valid.")
        return

    try:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
    except ValueError:
        print("Kesalahan: Input harus berupa angka.")
        return

    try:
        if pilihan == "1":
            hasil = tambah(a, b)
        elif pilihan == "2":
            hasil = kurang(a, b)
        elif pilihan == "3":
            hasil = kali(a, b)
        else:
            hasil = bagi(a, b)

        print("Hasil:", hasil)

    except ValueError as error:
        print("Kesalahan:", error)


if __name__ == "__main__":
    main()
