def hitung_diskon(harga_asli, persentase_diskon):
    """Fungsi untuk menghitung harga setelah diskon."""
    diskon = harga_asli * (persentase_diskon / 100)
    harga_akhir = harga_asli - diskon
    return harga_akhir

def jalankan_kalkulator_diskon():
    print("--- Kalkulator Harga Diskon Busana ---")
    try:
        # Input Harga
        harga_input = input("Masukkan harga asli item (Rp): ")
        harga_sebelum = float(harga_input)

        # Input Persentase Diskon
        diskon_input = input("Masukkan persentase diskon (%): ")
        diskon_persen = float(diskon_input)

        # Memanggil Fungsi
        harga_setelah = hitung_diskon(harga_sebelum, diskon_persen)

        print("-" * 38)
        print(f"Harga Awal: Rp {harga_sebelum:,.0f}")
        print(f"Diskon: {diskon_persen}%")
        print(f"💰 **Harga Akhir: Rp {harga_setelah:,.0f}**")
        print("-" * 38)

    except ValueError:
        print("❌ ERROR: Input harus berupa angka.")

# Input Hasil
jalankan_kalkulator_diskon()