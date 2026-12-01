import modul_restoran
import garis

print("======================================")
print("             RESTORANKU")
print("======================================")

# Memasukkan identitas pelanggan
pelanggan = input("Masukkan nama pelanggan : ")
no_meja = input("Masukkan nomor meja      : ")

# Menampilkan daftar menu
modul_restoran.daftar_menu()

# Menyiapkan list pesanan
nama_menu = []
harga_menu = []
jumlah_pesan = []
total_harga = []

# Memasukkan jumlah jenis menu
banyak_jenis = int(input("\nBerapa jenis menu yang ingin dipesan? "))

# Proses pemesanan
for i in range(banyak_jenis):
    print("\nPesanan ke-", i + 1)

    kode = input("Masukkan kode menu (NG/MA/AB/ES/JM): ")
    kode = kode.upper()

    nama, harga = modul_restoran.pilihan(kode)

    if harga == 0:
        print("Kode menu tidak tersedia.")
        continue

    jumlah = int(input("Masukkan jumlah porsi: "))
    total = harga * jumlah

    # Menyimpan pesanan
    nama_menu.append(nama)
    harga_menu.append(harga)
    jumlah_pesan.append(jumlah)
    total_harga.append(total)

# Menghitung jumlah pesanan
subtotal = sum(total_harga)
total_porsi = sum(jumlah_pesan)

# Menampilkan struk
modul_restoran.cetak_struk(
    pelanggan, no_meja, nama_menu,
    harga_menu, jumlah_pesan, total_harga
)

# Menghitung pembayaran
diskon, pajak, total_bayar = modul_restoran.hitung_pembayaran(
    subtotal, total_porsi
)

modul_restoran.cetak_pembayaran(
    subtotal, total_porsi, diskon, pajak, total_bayar
)

# Memasukkan uang pembayaran
uang_bayar = int(input("Masukkan uang pembayaran: Rp "))

uang_kembali = modul_restoran.hitung_kembalian(
    uang_bayar, total_bayar
)

# Menampilkan bagian akhir struk
print("\n============== PEMBAYARAN ==============")
print("Uang Bayar     : Rp", uang_bayar)
print("Uang Kembali   : Rp", uang_kembali)
garis.garis_pendek()
print("Terima kasih sudah berkunjung!")
print("          SELAMAT MENIKMATI")
garis.garis()