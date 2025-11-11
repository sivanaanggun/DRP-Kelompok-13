def saran_pakaian_berdasarkan_cuaca_dan_acara():
    """
    Memberikan saran pakaian berdasarkan suhu dan jenis acara dari input pengguna.
    """
    try:
        # Menerima input suhu dan mengubahnya menjadi integer
        suhu_input = input("Masukkan suhu saat ini (°C): ")
        suhu_celsius = int(suhu_input)

        # Menerima input jenis acara
        acara = input("Masukkan jenis acara (Formal/Kasual/Biasa): ").strip()
        print("-" * 30)
        print(f"Hasil Analisis: Suhu {suhu_celsius}°C, Acara '{acara}'")

        if suhu_celsius >= 30:
            # Kondisi 1: Suhu Panas
            rekomendasi = "Pakaian ringan, bahan katun atau linen."
        elif suhu_celsius >= 20:
            # Kondisi 2: Suhu Normal/Hangat
            rekomendasi = "Kemeja lengan pendek/blus dan celana panjang."
        else:
            # Kondisi 3: Suhu Dingin
            rekomendasi = "Jaket, sweater, atau mantel tebal."

        print(f"Saran Cuaca: {rekomendasi}")

        # If-Else bersarang (Nested If) untuk detail acara
        if "formal" in acara.lower():
            print("Tambahan: Wajib **Blazer/Jas** dan dasi/scarf.")
        elif "kasual" in acara.lower():
            print("Tambahan: Pilih sepatu sneakers atau sandal yang nyaman.")
        else:
            print("Tambahan: Pakaian standar sudah cukup.")

    except ValueError:
        print("❌ ERROR: Input suhu harus berupa angka.")

# Input Hasil
saran_pakaian_berdasarkan_cuaca_dan_acara()