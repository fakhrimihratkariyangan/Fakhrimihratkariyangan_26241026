Nama = input("Masukkan Nama:").strip()
Nim  = input("Masukkan Nim:").strip()

print("==========MANIPULASI STRING==========")

# Tampilkan Nama dalam huruf kapital semua
print("Nama kapital:", Nama.upper())

# Tampikan Nama dengan huruf awal kapital
print("Nama Title:", Nama.title()) 

# Hitung panjang Nama termasuk spasi
print("Panjang Nama:",len(Nama))

# Tampilkan huruf pertama dan terakhir Nama
print("Huruf Awal :", Nama [0])
print("Huruf Akhir:", Nama [-1])

# Ambil karakter awal dan akhir Nim
print("Awal Nim :", Nim[:2])
print("Akhir Nim :", Nim[-2:])

# Ulangi Nim sebanyak dua kali
print("Nim Diulang :", Nim *2)

print("=======================================")
