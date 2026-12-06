import csv
import os

stok_plafon = "stok_plafon.csv"

def inisialisasi_data():
    """membuat data awal pada toko plafon dan juga aksesorisnya."""
    if not os.path.exists(stok_plafon):
        data_pertama = [
            {
                "kode" : "AF20001 (4)",
                "harga" : 58700,
                "satuan" : "Lembar",
                "stok" : 100,
            },
            {
                "kode" : "AF20001 (5)",
                "harga" : 72000,
                "satuan" : "Lembar",
                "stok" : 100,
            },
            {
                "kode" : "AF20002 (4)",
                "harga" : 58700,
                "satuan" : "Lembar",
                "stok" : 100,
            },
            {
                "kode" : "AF20002 (5)",
                "harga" : 72000,
                "satuan" : "Lembar",
                "stok" : 100,
            },
            {
                "kode" : "HOLO (4x4)",
                "harga" : 58700,
                "satuan" : "Lembar",
                "stok" : 100,
            },
        ]
        simpan_stok (data_pertama)

def baca_stok():
    """membaca daftar barang dari file CSV."""
    barang = []
    with open(stok_plafon, mode="r", newline="", encoding="utf-8") as file :
        reader = csv.DictReader(file)

        for row in reader:
            row["harga"] = int(row["harga"])
            row["stok"] = int(row["stok"])
            barang.append(row)
    return barang


def simpan_stok (data_barang):
    """menympan barang ke file CSV"""
    with open (stok_plafon, mode="w", newline="", encoding="utf-8") as file :
        fieldnames = ["kode", "harga", "satuan", "stok"]  

        writer = csv.DictWriter (file, fieldnames=fieldnames) 
        writer.writeheader()
        writer.writerows(data_barang)
       
def tampilkan_stok():
    """menampilkan tabel stok barang"""
    data = baca_stok()
    print ("\n" + "=" * 65)
    print (f"{'KODE BARANG' :<7} |  { 'HARGA' :<12} | {'STOK' :<9} | SATUAN")
    print("-" * 65)
    for b in data:
        print (
            f"{b['kode'] :<7} | "
            f"Rp{b['harga'] :<12} |"
            f"{ b['stok']} |"
             f"{b['satuan']}"
        )
    print ("=" * 65)

def update_stok():
    """menambah barang atau restok barang lama"""
    data = baca_stok()

    tampilkan_stok()

    kode = input ("\n MAsukkan kode barang (misal: AF20001 atau kode lama) :").upper()

    for b in data:
        if b["kode"].upper() == kode:
            tambah = int(input(f"Tambah jumlah stok untuk {b['kode']}: "))
            b ["stok"] += tambah
            simpan_stok (data)
            print (f"Stok {b['stok']} berhasil diperbaharui menjadi {b['stok']}! ")
            return

    print("\n Barang belum tersedia.")
    print("silahkan masukkan data barang baru.")

    satuan = input("Satuan (Lembar/Batang/Dus) : ")
    harga = int(input("Harga Satuan (Rp): "))
    stok = int(input("Stok Awal: "))
    data.append({
        "kode" : kode,
        "satuan" : satuan,
        "harga" : harga,
        "stok" : stok,
    })
    simpan_stok(data)
    print ("\n Barang Baru Berhasil di Tambahkan!")

def menu_utama ():
    inisialisasi_data ()
    while True:
        print ("\n ===KETERSEDIAAN STOK PLAFON===")
        print ("1. Lihat harga dan stok")
        print ("2. Tambah atau Restock")
        print ("3. Keluar")

        pilihan = input ("pilih menu (1-3): ")
        if pilihan == "1" :
            tampilkan_stok()
        elif pilihan == "2":
            update_stok()
        elif pilihan == "3":
            print ("\nprogram ditutup")
            break
        else:
            print("\n pilihan tidak tersedia")

if __name__ == "__main__":
    menu_utama ()
