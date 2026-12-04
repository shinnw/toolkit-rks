# Toolkit RKS

Toolkit RKS merupakan program berbasis Command Line Interface (CLI) yang dibuat menggunakan Python untuk memenuhi tugas Praktikum Pekan 10.

## Identitas

- **Nama:** Bunga Tani Ansori Putri
- **NIM:** 4332601007
- **Kelas:** RKS 1A Pagi

## Fitur Program

Program ini memiliki beberapa fitur:

1. **Cek Port**  
   Memeriksa apakah nomor port yang dimasukkan berada dalam rentang valid, yaitu 1–65535.

2. **Hash Teks**  
   Menghasilkan nilai hash dari teks menggunakan algoritma SHA-256.

3. **Cek Integritas Berkas**  
   Memeriksa perubahan isi berkas dengan membandingkan nilai hash SHA-256 terhadap baseline.

4. **Memuat Data Port**  
   Membaca daftar port dari file `ports.txt`, memvalidasi data, dan melewati data yang tidak valid.

5. **Penanganan File Tidak Ditemukan**  
   Menggunakan `FileNotFoundError` agar program tetap berjalan ketika file `ports.txt` tidak tersedia.

## Teknologi yang Digunakan

- Python
- Library `hashlib`
- Git
- GitHub

## File dalam Proyek

| File | Keterangan |
|---|---|
| `P10-4332601007-Bunga_Tani_Ansori_Putri.py` | Program utama Toolkit RKS |
| `ports.txt` | Berisi daftar nomor port |
| `baseline-ports.txt` | Menyimpan hash awal untuk pemeriksaan integritas berkas |
| `README.md` | Dokumentasi proyek |

## Cara Menjalankan

1. Pastikan Python sudah terinstal.
2. Buka folder proyek melalui VS Code.
3. Buka terminal.
4. Jalankan perintah berikut:

   ```bash
   python P10-4332601007-Bunga_Tani_Ansori_Putri.py
   ```

5. Pilih menu yang tersedia pada program.
