Nama = input("Masukkan Nama lengkap:")
Nim = input("Masukkan Nim:")
Nilai = float(input("Masukkan Nilai:"))
Kehadiran = float(input("Masukkan Kehadiran (%):"))

# Menentukan nilai huruf
if Nilai >= 85:
    huruf = "A"
elif Nilai >= 70:
    huruf = "B"
elif Nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

# Menentukan status kelulusan 
if Nilai >= 70 and Kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

# Menampilkan hasil
print("==========HASIL AKADEMIK=========")
print("Nama :", Nama.title())
print("Nim :", Nim)
print("Nilai :", Nilai)
print("Kehadiran :", Kehadiran,"%")
print("Nilai huruf :", huruf)
print("status :", status)
print("==================================")


