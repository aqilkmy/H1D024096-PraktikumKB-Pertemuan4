# Sistem Pakar Diagnosa Kerusakan Komputer atau Laptop

## Deskripsi
Proyek ini adalah aplikasi sistem pakar berbasis Python dengan antarmuka GUI untuk mendiagnosa kerusakan komputer atau laptop berdasarkan gejala yang dipilih pengguna.

Aplikasi menggunakan basis pengetahuan berbentuk dictionary dan mesin inferensi sederhana berbasis kecocokan gejala.

## File Utama
- TugasPert5.py

## Fitur Utama
- Antarmuka GUI yang sudah di styling menggunakan Tkinter.
- Basis pengetahuan minimal 5 jenis kerusakan.
- Diagnosis otomatis berdasarkan gejala yang dipilih.
- Menampilkan hasil berupa:
  - Nama kerusakan
  - Gejala yang cocok
  - Tingkat keyakinan sederhana
  - Solusi singkat
- Penanganan kondisi jika gejala tidak cocok dengan kerusakan mana pun.

## Basis Pengetahuan
Program memuat 5 kerusakan utama berikut:
1. RAM Rusak
2. Power Supply (PSU) Lemah
3. Overheat Prosesor
4. VGA Bermasalah
5. Hardisk Corrupt

Setiap kerusakan memiliki:
- Daftar gejala
- Solusi perbaikan singkat

## Metode Inferensi
Mesin inferensi menggunakan aturan berbasis dictionary dengan alur:
1. Pengguna memilih satu atau lebih gejala.
2. Sistem mencocokkan gejala input dengan setiap aturan kerusakan.
3. Skor dihitung dengan rumus:

  skor = jumlah gejala cocok / total gejala pada kerusakan

4. Diagnosis dengan skor tertinggi dipilih sebagai hasil utama.
5. Jika tidak ada gejala yang cocok, sistem menampilkan pesan kerusakan tidak terdeteksi.

## Cara Menjalankan
1. Pastikan Python sudah terpasang.
2. Buka terminal di folder proyek.
3. Jalankan perintah:

  python TugasPert5.py

4. Di GUI:
  - Centang gejala yang sesuai.
  - Klik tombol Diagnosa.
  - Lihat hasil diagnosis dan solusi di panel kanan.

## Contoh Output
Jika pengguna memilih gejala:
- blue screen
- aplikasi sering crash

Kemungkinan hasil:
- Kerusakan: RAM Rusak
- Solusi: Bersihkan pin RAM dengan penghapus lalu pasang kembali

## Catatan Pengembangan Lanjutan
- Tambah jumlah aturan dan gejala agar diagnosis lebih akurat.
- Simpan riwayat diagnosis ke file.
- Tambahkan tingkat keyakinan multi-hasil, bukan hanya hasil terbaik.
- Kembangkan versi web atau mobile.
