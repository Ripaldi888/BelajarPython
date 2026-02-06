# kelas = "1IA04"
# if kelas == "1IA04":
#     print("kelas "+ kelas)


# a = 5

# if a >= 5:
#     print("ini adalah 5")


# kunci = "python"

# password = input("masukkan password :")

# if password == kunci:
#     print("passowrd benar")
# else:
#     print("password salah")




# angka = int(input("masukkan sebuah bilangan :"))

# if angka > 0:
#     print("angka merupakan bilangan positif")
# elif angka < 0:
#     print("angka merupakan bilangan negatif")
# else:
#     print("angka merupakan 0")

# x = 3

# if 0 < x:
#     if x < 10:
#         print(x,"bilangan positif")

# if 0 < x and x < 10:
#     print(x,"bilangan positif")

# if 0 < x < 10:
#     print(x,"bilangan positif")


# angka = int(input("Masukkan angka: "))

# if angka == 0:
#     print("Angka yang diinput adalah 0")
# elif angka % 2 == 1:
#     print("Angka yang diinput adalah bilangan ganjil")
# else:
#     print("Angka yang diinput adalah bilangan genap")


nama = input("masukkan nama : ")
kelas = input("masukkan kelas : ")
matkul = input("masukkan matkul : ")
npm = input("masukkan npm : ")
uts = int(input("masukkan nilai uts : "))
ujian_utama = int(input("masukkan nilai ujian utama : "))

nilai_total = (0.5 * uts) + (0.5 * ujian_utama)

if nilai_total >= 86:
    grade = 'A'
elif nilai_total >= 71:
    grade = 'B'
elif nilai_total >= 61:
    grade = 'C'
else:
    grade = 'D'

print(f"nama : {nama} kelas : {kelas} matkul : {matkul} npm : {npm} nilai uts : {uts} nilai ujian utama : {ujian_utama} nilai total : {nilai_total} grade : {grade}")