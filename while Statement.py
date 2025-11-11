def hitung_total_belanja_busana():
    """
    Menghitung total harga belanja busana dengan input berulang dari pengguna.
    """
    print("--- Kalkulator Total Belanja Busana ---")
    total_harga = 0
    jumlah_item = 0

    # While loop akan terus berjalan hingga pengguna menghentikannya
    while True:
        try:
            input_harga = input(
                f"Masukkan harga item ke-{jumlah_item + 1} (atau 'selesai' untuk mengakhiri): "
            )

            if input_harga.lower() == 'selesai':
                break  # Keluar dari loop

            harga_item = int(input_harga)

            if harga_item < 0:
                print("Harga tidak boleh negatif.")
                continue

            # Menambahkan harga item ke total
            total_harga += harga_item
            jumlah_item += 1

        except ValueError:
            print("❌ ERROR: Input harus berupa angka atau kata 'selesai'.")

    # For loop (tambahan): Menampilkan ringkasan
    print("\n--- Ringkasan Belanja ---")
    if jumlah_item > 0:
        print(f"Anda memasukkan data untuk {jumlah_item} item.")
        print(f"💰 Total keseluruhan belanja: **Rp {total_harga:,}**")
    else:
        print("Tidak ada item yang dimasukkan.")

# Input Hasil
hitung_total_belanja_busana()