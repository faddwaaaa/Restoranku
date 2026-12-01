import garis

# Fungsi untuk menampilkan daftar menu
def daftar_menu():
    print("\n============== DAFTAR MENU ==============")
    print("Kode  Nama Menu             Harga")
    garis.garis_satu()
    print("NG    Nasi Goreng           Rp 25.000")
    print("MA    Mie Ayam              Rp 20.000")
    print("AB    Ayam Bakar            Rp 30.000")
    print("ES    Es Teh                Rp 5.000")
    print("JM    Jus Mangga            Rp 10.000")
    garis.garis()


# Fungsi untuk menentukan nama dan harga menu
def pilihan(kode):
    if kode == "NG":
        nama = "Nasi Goreng"
        harga = 25000
    elif kode == "MA":
        nama = "Mie Ayam"
        harga = 20000
    elif kode == "AB":
        nama = "Ayam Bakar"
        harga = 30000
    elif kode == "ES":
        nama = "Es Teh"
        harga = 5000
    elif kode == "JM":
        nama = "Jus Mangga"
        harga = 10000
    else:
        nama = "Tidak Ada"
        harga = 0

    return nama, harga


# Fungsi untuk menghitung pembayaran
def hitung_pembayaran(subtotal, total_porsi):
    if total_porsi >= 3:
        diskon = int(subtotal * 10 / 100)
    else:
        diskon = 0

    pajak = int(subtotal * 10 / 100)

    total_bayar = subtotal - diskon - pajak

    return diskon, pajak, total_bayar


# Fungsi untuk menampilkan struk
def cetak_struk(pelanggan, no_meja, nama_menu, harga_menu, jumlah_pesan, total_harga):
    print("\n=============== STRUK PEMESANAN ===============")
    print("Nama Pelanggan : ", pelanggan)
    print("Nomor Meja     : ", no_meja)
    garis.garis_satu()

    print(f"{'No':<4}{'Nama Menu':<15}{'Harga':<11}{'Jumlah':<8}{'Total'}")
    garis.garis_satu()

    for i in range(len(nama_menu)):
        print(f"{i+1:<4}{nama_menu[i]:<15}{'Rp '+str(harga_menu[i]):<11}{jumlah_pesan[i]:<8}{'Rp '+str(total_harga[i])}")

    garis.garis_satu()


# Fungsi untuk menampilkan pembayaran
def cetak_pembayaran(subtotal, total_porsi, diskon, pajak, total_bayar):
    print("Subtotal       : Rp", subtotal)
    print("Total Porsi    : ", total_porsi)
    print("Diskon         : Rp", diskon)
    print("Pajak          : Rp", pajak)
    print("Total Bayar    : Rp", total_bayar)
    garis.garis_satu()


# Fungsi untuk menghitung uang kembalian
def hitung_kembalian(uang_bayar, total_bayar):
    if uang_bayar >= total_bayar:
        uang_kembali = uang_bayar - total_bayar
    else:
        uang_kembali = 0
        print("Uang pembayaran kurang!")

    return uang_kembali