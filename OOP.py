class Pakaian:
    """Kelas untuk merepresentasikan item pakaian."""

    def __init__(self, nama, jenis, harga):
        self.nama = nama
        self.jenis = jenis
        self.harga = harga

    def tampilkan_info(self):
        """Mengembalikan deskripsi item."""
        return f"Item: {self.nama} ({self.jenis}) | Harga: Rp {self.harga:,}"

    def cek_kelayakan_harga(self):
        """Metode menggunakan If statement untuk kategorisasi."""
        if self.harga > 700000:
            return "Kategori: **Premium** 👑"
        elif self.harga > 300000:
            return "Kategori: Menengah ✨"
        else:
            return "Kategori: Ekonomis 👍"

def buat_objek_pakaian_dari_input():
    """
    Mengambil input dari pengguna dan membuat objek Pakaian baru.
    """
    print("--- Pendaftaran Item Busana Baru ---")
    try:
        # Input data untuk atribut objek
        nama_input = input("Nama Item Pakaian: ").strip()
        jenis_input = input("Jenis Item (Atasan/Bawahan/Aksesoris): ").strip()
        harga_input = input("Harga Item (Rp): ")
        harga = int(harga_input)

        # Membuat Objek (Instansiasi)
        item_baru = Pakaian(nama_input, jenis_input, harga)

        print("-" * 30)
        print("✅ Objek Pakaian Berhasil Dibuat!")
        print(item_baru.tampilkan_info())
        print(item_baru.cek_kelayakan_harga())
        print("-" * 30)

    except ValueError:
        print("❌ ERROR: Input harga harus berupa angka.")

# Input
buat_objek_pakaian_dari_input()