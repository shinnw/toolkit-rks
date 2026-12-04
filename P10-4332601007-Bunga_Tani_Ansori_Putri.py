# Nama: Bunga Tani Ansori Putri
# Nim: 4332601007
# Kelas: RKS 1A Pagi

import hashlib

# Fungsi untuk mengecek port
def menu_cek_port(ports):
    if not ports:
        print("Belum ada port untuk dicek.")
        return

    try:
        input_ports = int(input("Port: "))
    except ValueError:
        print("Port harus angka.")
        return

    if 1 <= input_ports <= 65535:
        print(f"Port {input_ports} valid.")
        ports.append(input_ports)
        print(f"Port {input_ports} dicatat.")
    else:
        print("Port tidak valid")

# Fungsi untuk menghitung hash teks
def menu_hash():
    teks = input("Teks: ")
    hasil = hashlib.sha256(teks.encode()).hexdigest()[:16]
    print("Hash:", hasil)

# Fungsi hash berkas dari Pekan IX
def hash_berkas(nama):
    with open(nama, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]

# SOAL 1
# Menu untuk mengecek integritas berkas
def menu_cek_integritas():
    nama_berkas = input("Nama berkas: ").strip()

    if nama_berkas == "":
        print("Nama berkas tidak boleh kosong.")
        return

    try:
        sekarang = hash_berkas(nama_berkas)
    except FileNotFoundError:
        print(nama_berkas, "tidak ditemukan")
        return

    nama_baseline = "baseline-" + nama_berkas

    try:
        with open(nama_baseline, "r") as f:
            baseline = f.read().strip()
    except FileNotFoundError:
        with open(nama_baseline, "w") as f:
            f.write(sekarang)

        print(f"Baseline disimpan ke {nama_baseline}")

    else:
        if baseline == sekarang:
            print(f"AMAN: {nama_berkas} tidak berubah")
        else:
            print(f"PERINGATAN: {nama_berkas} berubah!")

# SOAL 3
# Fungsi untuk memuat data dari berkas
def muat(nama):
    ports = []
    try:
        with open(nama, "r") as f:
            for baris in f:
                try:
                    port = int(baris.strip())

                    if 1 <= port <= 65535:
                        ports.append(port)
                    else:
                        print(f"Data dilewati: {baris.strip()}")

                except ValueError:
                    print(f"Data dilewati {baris.strip()}")

    except FileNotFoundError:
        print(f"{nama} tidak ada, mulai dengan data kosong.")

    return ports

def main():
    ports = muat("ports.txt")
    print(f"Dimuat: {ports}")

    while True:
        print("\n== TOOLKIT RKS ==")
        print("1. Cek Port")
        print("2. Hash")
        print("3. Cek integritas berkas")
        print("0. Keluar")

        pilih = input("Pilih [1/2/3/0]: ").strip()
        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash()
        elif pilih == "3":
            menu_cek_integritas()
        elif pilih == "0":
            break
        else:
            print(f"Pilihan tidak ada, pilih 1/2/3/0.")

if __name__ == "__main__":
    main()

