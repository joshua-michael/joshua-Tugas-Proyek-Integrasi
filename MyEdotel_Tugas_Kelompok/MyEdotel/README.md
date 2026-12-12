# Proyek MyEdotel — Sistem Manajemen Kamar Hotel

## Cara menjalankan
1. Pastikan Python 3 sudah terpasang.
2. Buka terminal di folder `MyEdotel`.
3. Jalankan:

```bash
python main.py
```

## Isi program
Program ini mengimplementasikan proyek integrasi pada modul:
- Abstract class `KamarHotel`.
- Encapsulation untuk `__stok` dan `__harga_dasar`.
- Getter stok dan method `tambah_stok()` dengan validasi stok negatif.
- Inheritance melalui `KamarDeluxe` dan `KamarStandard`.
- Polymorphism melalui override `tampilkan_detail()` dan `hitung_harga_total()`.
- Fungsi luar class `proses_transaksi(daftar_pesanan)` untuk menghitung tagihan dari daftar kamar campuran.

## Penjelasan struktur kode

### 1. `from abc import ABC, abstractmethod`
`ABC` digunakan sebagai dasar abstract class. `abstractmethod` menandai method yang wajib dibuat oleh class turunan.

### 2. Class `KamarHotel`
Ini adalah parent class sekaligus kerangka umum kamar hotel.
- `nama_kamar` menyimpan nama kamar.
- `self.__stok` menyimpan jumlah kamar tersedia secara private.
- `self.__harga_dasar` menyimpan tarif per malam secara private.
- `get_stok()` menjadi getter untuk membaca stok.
- `tambah_stok(jumlah)` menolak penambahan dengan angka negatif. Jika valid, jumlah tersebut ditambahkan ke stok.
- `get_harga_dasar()` menyediakan akses terkontrol agar class turunan dapat menghitung harga tanpa membaca atribut private secara langsung.
- `tampilkan_detail()` dan `hitung_harga_total()` adalah abstract method. Karena itu, `KamarHotel` tidak dapat dibuat menjadi objek secara langsung.

### 3. Class `KamarDeluxe`
`KamarDeluxe(KamarHotel)` mewarisi data dan method umum dari `KamarHotel`.
- Constructor memanggil `super().__init__(...)` agar nama, stok awal, dan harga dasar diatur oleh parent.
- `fasilitas` adalah atribut khusus Deluxe.
- `tampilkan_detail()` menampilkan fasilitas dan pajak 10%.
- `hitung_harga_total(jumlah_malam)` menghitung `(harga dasar + pajak 10%) × jumlah malam`.

### 4. Class `KamarStandard`
Class ini juga mewarisi `KamarHotel`.
- `kapasitas` adalah atribut khusus Standard.
- `tampilkan_detail()` menampilkan kapasitas dan pajak 5%.
- `hitung_harga_total(jumlah_malam)` menghitung `(harga dasar + pajak 5%) × jumlah malam`.

### 5. Polymorphism
Kedua class anak mempunyai nama method yang sama, yaitu `tampilkan_detail()` dan `hitung_harga_total()`, tetapi isi perhitungannya berbeda. Saat program memanggil method pada objek kamar, Python menjalankan versi yang sesuai dengan tipe objek tersebut.

### 6. Fungsi `proses_transaksi(daftar_pesanan)`
Fungsi ini berada di luar class. Parameter `daftar_pesanan` berisi pasangan `(objek_kamar, jumlah_malam)`.
- Loop membaca setiap pesanan.
- `kamar.tampilkan_detail()` menampilkan informasi sesuai jenis kamar.
- `kamar.hitung_harga_total(jumlah_malam)` menghitung subtotal sesuai pajak kamar.
- Semua subtotal dijumlahkan menjadi total tagihan.

### 7. Program utama
Program membuat:
- 1 Kamar Deluxe Sea View, harga dasar Rp1.500.000, fasilitas Private Pool.
- 1 Kamar Standard Superior, harga dasar Rp500.000, kapasitas 2 Orang.

Kemudian program mencoba menambah stok Deluxe sebanyak 10, mencoba menambah stok Standard sebanyak -5 (ditolak), lalu menambah stok Standard sebanyak 20. Terakhir, program memproses pesanan Deluxe selama 2 malam dan Standard selama 1 malam.

## Hasil perhitungan
- Deluxe: (Rp1.500.000 + 10%) × 2 malam = Rp3.300.000.
- Standard: (Rp500.000 + 5%) × 1 malam = Rp525.000.
- Total: Rp3.825.000.

Hasil tersebut mengikuti contoh output target pada modul.
