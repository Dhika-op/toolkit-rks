# Nama Lengkap: Dhika Bayu Kurniawan | NIM: 4332611047 | Kelas: RKS 1B Malam

import hashlib
import os.path


# Fungsi hash dari Pekan IX
def hitung_sha256(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Soal 1

def cek_integritas():
    nama = input("Nama berkas: ").strip()
    if not os.path.exists(nama):
        print(f"{nama} tidak ditemukan.")
        return

    berkas_baseline = f"baseline-{nama}"
    sekarang = hitung_sha256(nama)

    if not os.path.exists(berkas_baseline):
        with open(berkas_baseline, "w") as f:
            f.write(sekarang)
        print(f"Baseline disimpan ke {berkas_baseline}")
    else:
        with open(berkas_baseline, "r") as f:
            baseline_tersimpan = f.read().strip()
        if sekarang == baseline_tersimpan:
            print(f"AMAN: {nama} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama} BERUBAH!")


# Soal 3

def muat_port():
    daftar = []
    try:
        with open("ports.txt", "r") as f:
            for baris in f:
                baris = baris.strip()
                try:
                    port = int(baris)
                except ValueError:
                    print(f"Dilewati: {baris}")
                    continue
                if 1 <= port <= 65535:
                    daftar.append(port)
                else:
                    print(f"Dilewati: {port}")
    except FileNotFoundError:
        print("ports.txt tidak ada, mulai dengan data kosong.")
    return daftar


def cek_port(daftar):
    if not daftar:
        print("Belum ada port untuk dicek.")
        return
    for port in daftar:
        print(f"Port {port} valid")



daftar_port = muat_port()

while True:
    print("\n1. Cek port")
    print("2. ")
    print("3. Cek integritas berkas")
    print("0. Keluar")
    pilihan = input("Pilih [1/2/3/0]: ").strip()

    if pilihan == "1":
        cek_port(daftar_port)
    elif pilihan == "2":
        print("Menu 2 belum diisi.")
    elif pilihan == "3":
        cek_integritas()
    elif pilihan == "0":
        break
    else:
        print("Pilihan tidak valid.")
