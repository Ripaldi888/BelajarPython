print("=== SISTEM MANAJEMEN NILAI MAHASISWA ===")
nama = input("Masukkan nama mahasiswa: ")
npm = int(input("Masukkan NPM: "))
jumlah_matkul = int(input("Jumlah mata kuliah: "))

nilai_matkul = []

for i in range(jumlah_matkul):
    nilai = float(input(f"Masukkan nilai mata kuliah ke {i+1}: "))
    nilai_matkul.append(nilai)

total = sum(nilai_matkul)
rata = total / jumlah_matkul

if rata >= 85:
    status = "lulus - Predikat A"
elif rata >= 75:
    status = "lulus - Predikat B"
elif rata >= 65:
    status = "lulus - Predikat C"
else:
    status = "tidak lulus"

print("\n=== HASIL NILAI ====")
print("Nama Mahasiswa:", nama)
print("NPM: ",npm)
print("Jumlah Mata Kuliah: ", jumlah_matkul)
print("Nilai Mata Kuliah: ", nilai_matkul)
print("Total Nilai:", total)
print("Rata-rata :", round(rata, 2))
print("Status: ", status)

print("\nProgram selesai.")