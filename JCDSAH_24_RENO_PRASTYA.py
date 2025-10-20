from datetime import datetime
from tabulate import tabulate

data_mobil = [
    {
        "plat": "BK 1084 PN", 
        "merk": "SUZUKI", 
        "model": "XL 7 BETA", 
        "tahun": 2024, 
        "warna": "MERAH", 
        "transmisi": "Manual", 
        "bahan_bakar": "Bensin", 
        "harga": 400000
        },
    {
        "plat": "BK 1175 RN", 
        "merk": "TOYOTA", 
        "model": "AVANZA", 
        "tahun": 2025, 
        "warna": "SILVER", 
        "transmisi": "Matic", 
        "bahan_bakar": "Bensin", 
        "harga": 450000
        },
    {
        "plat": "BK 1890 RP", 
        "merk": "HONDA", 
        "model": "BRV", 
        "tahun": 2023, 
        "warna": "PUTIH", 
        "transmisi": "Manual", 
        "bahan_bakar": "Bensin", 
        "harga": 350000
        },
    {
        "plat": "BK 1306 PL", 
        "merk": "MITSUBISHI", 
        "model": "PAJERO SPORT", 
        "tahun": 2024, 
        "warna": "HITAM", 
        "transmisi": "Matic", 
        "bahan_bakar": "Solar", 
        "harga": 550000
        }
]

rentals = []
payments = []

def cari_mobil(plat):
    for mobil in data_mobil:
        if mobil["plat"].upper() == plat.upper():
            return mobil
    return None

def input_date(prompt):
    while True:
        tanggal_str = input(prompt).strip()
        try:
            return datetime.strptime(tanggal_str, "%d-%m-%Y").date()
        except ValueError:
            print("Format tanggal salah")

def daftar_mobil():
    if not data_mobil:
        print("Belum ada data mobil.")
        return
    rows = [
            [m["plat"], 
             m["merk"], 
             m["model"], 
             m["tahun"], 
             m["warna"], 
             m["transmisi"], 
             m["bahan_bakar"], 
             f"Rp {m['harga']:,}"
             ] 
                for m in data_mobil]
    print(tabulate(rows, headers=[
                                    "Plat", 
                                    "Merk", 
                                    "Model", 
                                    "Tahun", 
                                    "Warna", 
                                    "Transmisi", 
                                    "Bahan Bakar", 
                                    "Harga/Hari"
                                    ], 
                                        tablefmt="grid"))

def tambah_mobil():
    plat = input("Plat: ").strip()
    if cari_mobil(plat):
        print("Plat sudah terdaftar!")
        return
    merk = input("Merk: ").strip()
    model = input("Model: ").strip()
    try:
        tahun = int(input("Tahun: ").strip())
    except ValueError:
        print("Tahun harus angka.")
        return
    warna = input("Warna: ").strip()
    transmisi = input("Transmisi (Manual/Matic): ").strip()
    bahan = input("Bahan bakar: ").strip()
    try:
        harga = int(input("Harga sewa per hari: ").strip())
    except ValueError:
        print("Harga harus angka.")
        return
    data_mobil.append(
                        {
                            "plat": plat, 
                            "merk": merk, 
                            "model": model, 
                            "tahun": tahun, 
                            "warna": warna, 
                            "transmisi": transmisi, 
                            "bahan_bakar": bahan, 
                            "harga": harga
                         }
                     )
    print("Mobil berhasil ditambahkan!")

def update_mobil():
    plat = input("Masukkan plat mobil yang akan diubah: ").strip()
    mobil = cari_mobil(plat)
    if not mobil:
        print("Mobil tidak ditemukan.")
        return
    print("Kosongkan jika tidak ingin mengubah.")
    merk = input(f"Merk [{mobil['merk']}]: ").strip() or mobil["merk"]
    model = input(f"Model [{mobil['model']}]: ").strip() or mobil["model"]
    tahun_input = input(f"Tahun [{mobil['tahun']}]: ").strip()
    if tahun_input:
        try:
            tahun = int(tahun_input)
        except ValueError:
            tahun = mobil["tahun"]
            print("Tahun tidak valid")
    else:
        tahun = mobil["tahun"]
    warna = input(f"Warna [{mobil['warna']}]: ").strip() or mobil["warna"]
    transmisi = input(f"Transmisi [{mobil['transmisi']}]: ").strip() or mobil["transmisi"]
    bahan = input(f"Bahan bakar [{mobil['bahan_bakar']}]: ").strip() or mobil["bahan_bakar"]
    harga_input = input(f"Harga/Hari [{mobil['harga']}]: ").strip()
    harga = mobil["harga"]
    if harga_input:
        try:
            harga = int(harga_input)
        except ValueError:
            print("Harga tidak valid, menggunakan harga lama.")
    mobil.update(
                    {
                        "merk": merk, 
                        "model": model, 
                        "tahun": tahun, 
                        "warna": warna, 
                        "transmisi": transmisi, 
                        "bahan_bakar": bahan, 
                        "harga": harga
                    }
                )
    print("Data mobil berhasil diupdate!")

def hapus_data_mobil():
    plat = input("Masukkan plat mobil yang akan dihapus: ").strip()
    mobil = cari_mobil(plat)
    if not mobil:
        print("Mobil tidak ditemukan.")
        return
    konfirmasi = input(f"Yakin hapus {mobil['merk']} {mobil['model']} ({mobil['plat']})? [y/N]: ").strip().lower()
    if konfirmasi == "y":
        data_mobil.remove(mobil)
        print("Mobil dihapus.")
    else:
        print("Batal hapus.")

def rental_form():
    nama = input("Nama penyewa: ").strip()
    no_ktp = input("No KTP: ").strip()
    plat = input("Plat mobil: ").strip()
    mobil = cari_mobil(plat)
    if not mobil:
        print("Mobil tidak ditemukan!")
        return
    tanggal_sewa = input_date("Tanggal sewa: ")
    tanggal_kembali_rencana = input_date("Tanggal kembali rencana: ")

    rentals.append(
                    {
                        "nama": nama,
                        "no_ktp": no_ktp,
                        "plat": mobil["plat"],
                        "tanggal_sewa": tanggal_sewa,
                        "tanggal_kembali_rencana": tanggal_kembali_rencana
                     }
                  )

    
    print(f"Sukses: {nama} menyewa {mobil['merk']} ({mobil['plat']}) dari {tanggal_sewa.strftime('%d-%m-%Y')} sampai {tanggal_kembali_rencana.strftime('%d-%m-%Y')}")

def list_rentals():
    if not rentals:
        print("Belum ada data sewa.")
        return
    
    rows = [[r["plat"], r["nama"], r["no_ktp"], r["tanggal_sewa"].strftime("%d-%m-%Y")] for r in rentals]
    print(tabulate(rows, headers=["Plat", "Nama", "No KTP", "Tanggal Sewa"], tablefmt="grid"))

def payment_form():
    if not rentals:
        print("Belum ada data sewa.")
        return

    plat = input("Masukkan plat mobil: ").strip().upper()
    rental = None
    for r in rentals:
        if r["plat"].upper() == plat:
            rental = r
            break

    if rental is None:
        print("Data sewa tidak ditemukan.")
        return

    print("\n=== Data Sewa Pelanggan ===")
    print(f"Nama Penyewa : {rental['nama']}")
    print(f"No KTP       : {rental['no_ktp']}")
    
    print(f"Tanggal Sewa : {rental['tanggal_sewa'].strftime('%d-%m-%Y')}")
    print(f"Plat Mobil   : {rental['plat']}")

    tanggal_kembali_input = input("Tanggal kembali sesungguhnya : ")
    try:
        
        tanggal_kembali = datetime.strptime(tanggal_kembali_input, "%d-%m-%Y").date()
    except ValueError:
        print("Format tanggal salah!")
        return

    mobil = cari_mobil(rental["plat"])
    harga_per_hari = mobil["harga"]
    lama_sewa = (tanggal_kembali - rental["tanggal_sewa"]).days
    if lama_sewa < 1:
        lama_sewa = 1

    denda = 0
    if tanggal_kembali > rental["tanggal_kembali_rencana"]:
        keterlambatan = (tanggal_kembali - rental["tanggal_kembali_rencana"]).days
        denda = keterlambatan * 50000
        print(f"Terlambat {keterlambatan} hari, denda Rp {denda:,}")

    total_bayar = (lama_sewa * harga_per_hari) + denda

    print("\n=== Rincian Pembayaran ===")
    print(f"Lama sewa      : {lama_sewa} hari")
    print(f"Harga per hari : Rp {harga_per_hari:,}")
    print(f"Denda          : Rp {denda:,}")
    print(f"Total bayar    : Rp {total_bayar:,}")

    payments.append({
        "plat": rental["plat"],
        "nama": rental["nama"],
        "tanggal_sewa": rental["tanggal_sewa"],
        "tanggal_kembali": tanggal_kembali,
        "lama_sewa": lama_sewa,
        "harga": harga_per_hari,
        "denda": denda,
        "total": total_bayar
    })

    rentals.remove(rental)
    print("Pembayaran berhasil disimpan!")

def list_payments():
    if not payments:
        print("Belum ada pembayaran.")
        return
    
    rows = [
            [
                p["plat"], 
                p["nama"], 
                p["tanggal_sewa"].strftime("%d-%m-%Y"), 
                p["tanggal_kembali"].strftime("%d-%m-%Y"), 
                p["lama_sewa"], f"Rp {p['total']:,}"
            ] 
                for p in payments]
    print(tabulate(rows, headers=["Plat", "Nama", "Tgl Sewa", "Tgl Kembali", "Lama Sewa", "Total Bayar"], tablefmt="grid"))

def show_menu():
    print("\n=== Prasetyo Rental Mobil ===")
    print("1. Lihat daftar mobil")
    print("2. Tambah mobil")
    print("3. Ubah data mobil")
    print("4. Hapus mobil")
    print("5. Form sewa")
    print("6. Lihat daftar sewa")
    print("7. Form bayar")
    print("8. Lihat pembayaran")
    print("9. Keluar")

def main():
    while True:
        show_menu()
        pilihan = input("Pilih menu (1-9): ").strip()
        if pilihan == "1":
            daftar_mobil()
        elif pilihan == "2":
            tambah_mobil()
        elif pilihan == "3":
            update_mobil()
        elif pilihan == "4":
            hapus_data_mobil()
        elif pilihan == "5":
            rental_form()
        elif pilihan == "6":
            list_rentals()
        elif pilihan == "7":
            payment_form()
        elif pilihan == "8":
            list_payments()
        elif pilihan == "9":
            print("Terima kasih")
            break
        else:
            print("Pilihan tidak sesuai")

if __name__ == "__main__":
    main()
