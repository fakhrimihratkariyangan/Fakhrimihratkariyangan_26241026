Nama = input("Masukkan Nama")
Nim = input("Masukkan Nim")

Dua_digit = Nim[-2:]
angka = int(Dua_digit)

print("==============ANALISIS NIM====================")
print("Nama:", Nama.title())
print("Nim:", Nim)
print("Dua digit akhir:",Dua_digit)

#IF-ELSE pertama: menentukan genap atau ganjil
if angka % 2 == 0:
    print("jenis bilangan:Genap")
else:
    print("jenis bilangan:Ganjil") 

# IF-ELSE kedua: menentukan kategori angka
if angka >= 50:
    print("Kategori angka: 50 atau lebih")
else:
    print("Kategori angka: kurang dari 50")    

print("=================================")             


