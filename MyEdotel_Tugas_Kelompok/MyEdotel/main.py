from abc import ABC, abstractmethod


class KamarHotel(ABC):
    """Kerangka dasar untuk semua tipe kamar hotel."""

    def __init__(self, nama_kamar, harga_dasar):
        self.nama_kamar = nama_kamar
        self.__stok = 0
        self.__harga_dasar = harga_dasar

    def get_stok(self):
        """Getter untuk melihat jumlah kamar yang tersedia."""
        return self.__stok

    def tambah_stok(self, jumlah):
        """Menambah stok; jumlah negatif ditolak."""
        if jumlah < 0:
            print(
                f"Gagal update stok {self.nama_kamar}! "
                f"Stok tidak boleh negatif ({jumlah})."
            )
            return

        self.__stok += jumlah
        print(
            f"Berhasil menambahkan stok {self.nama_kamar}: "
            f"{jumlah} unit."
        )

    def get_harga_dasar(self):
        """Mengambil harga dasar untuk perhitungan pada class turunan."""
        return self.__harga_dasar

    @abstractmethod
    def tampilkan_detail(self):
        """Menampilkan informasi khusus tipe kamar."""
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah_malam):
        """Menghitung harga sewa beserta pajak."""
        pass


class KamarDeluxe(KamarHotel):
    def __init__(self, nama_kamar, harga_dasar, fasilitas):
        super().__init__(nama_kamar, harga_dasar)
        self.fasilitas = fasilitas

    def tampilkan_detail(self):
        harga = self.get_harga_dasar()
        pajak = harga * 0.10
        print(f"[DELUXE] {self.nama_kamar} | Fasilitas: {self.fasilitas}")
        print(
            f"Harga Dasar/Malam: Rp {harga:,.0f} | "
            f"Pajak(10%): Rp {pajak:,.0f}"
        )

    def hitung_harga_total(self, jumlah_malam):
        harga = self.get_harga_dasar()
        pajak = harga * 0.10
        return (harga + pajak) * jumlah_malam


class KamarStandard(KamarHotel):
    def __init__(self, nama_kamar, harga_dasar, kapasitas):
        super().__init__(nama_kamar, harga_dasar)
        self.kapasitas = kapasitas

    def tampilkan_detail(self):
        harga = self.get_harga_dasar()
        pajak = harga * 0.05
        print(f"[STANDARD] {self.nama_kamar} | Kapasitas: {self.kapasitas}")
        print(
            f"Harga Dasar/Malam: Rp {harga:,.0f} | "
            f"Pajak(5%): Rp {pajak:,.0f}"
        )

    def hitung_harga_total(self, jumlah_malam):
        harga = self.get_harga_dasar()
        pajak = harga * 0.05
        return (harga + pajak) * jumlah_malam


def proses_transaksi(daftar_pesanan):
    """Mencetak detail pesanan dan menjumlahkan seluruh tagihan."""
    total_tagihan = 0

    print("\n--- STRUK PEMESANAN ---")

    for nomor, (kamar, jumlah_malam) in enumerate(daftar_pesanan, start=1):
        print(f"{nomor}. ", end="")
        kamar.tampilkan_detail()

        subtotal = kamar.hitung_harga_total(jumlah_malam)
        print(
            f"Menginap: {jumlah_malam} malam | "
            f"Subtotal: Rp {subtotal:,.0f}\n"
        )
        total_tagihan += subtotal

    print("----------------------------------------")
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("----------------------------------------")


# --- PROGRAM UTAMA ---

print("--- SETUP DATA KAMAR ---")

kamar_deluxe = KamarDeluxe(
    "Kamar Deluxe Sea View",
    1_500_000,
    "Private Pool"
)

kamar_standard = KamarStandard(
    "Kamar Standard Superior",
    500_000,
    "2 Orang"
)

# Admin mengatur stok kamar.
kamar_deluxe.tambah_stok(10)
kamar_standard.tambah_stok(-5)
kamar_standard.tambah_stok(20)

# Tamu memesan 2 malam Deluxe dan 1 malam Standard.
daftar_pesanan = [
    (kamar_deluxe, 2),
    (kamar_standard, 1)
]

proses_transaksi(daftar_pesanan)
