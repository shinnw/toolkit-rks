# Nama: Bunga Tani Ansori Putri
# Nim: 4332601007
# Kelas: RKS 1A Pagi

import hashlib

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
            print("Sampai jumpa")
            tulis_laporan("laporan.txt", ports)
            break
        else:
            print(f"Pilihan {pilih} tidak dikenal")

if __name__ == "__main__":
    main()

