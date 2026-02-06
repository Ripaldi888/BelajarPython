# import datetime as dt


# print ("silahkan masukkan tanggal, \nbulan dan tahun lahir anda\n")

# tanggal = int(input("tanggal \t: "))
# bulan = int(input("bulan \t\t: "))
# tahun = int(input("tahun \t\t: "))

# tanggal_lahir = dt.date(tahun, bulan, tanggal)
# print (f"tanggal lahir anda adalah :{tanggal_lahir}")

# hari_ini = dt.date.today()
# print (f"hari ini adalah : {hari_ini}")

# umur_hari = hari_ini - tanggal_lahir
# umur_tahun = umur_hari.days // 365
# umur_bulan = (umur_hari.days % 365) // 30

# print (f"umur anda adalah : {umur_tahun} tahun, {umur_bulan} bulan")

# print(20*"=")
# print("Kalkulator Sederhana")
# print(20*"=" + "\n")

# angkaPertama = float(input("Masukkan angka pertama : "))
# operator = input("Masukkan operator (+, -, *, /) : ")
# angkaKedua = float(input("Masukkan angka kedua : "))

# if operator == "+":
#     hasil = angkaPertama + angkaKedua
#     print(f"Hasil dari {angkaPertama} + {angkaKedua} adalah {hasil}")
# elif operator == "-":
#     hasil = angkaPertama - angkaKedua
#     print(f"Hasil dari {angkaPertama} + {angkaKedua} adalah {hasil}")

# elif operator == "*":
#     hasil = angkaPertama * angkaKedua
#     print(f"Hasil dari {angkaPertama} + {angkaKedua} adalah {hasil}")

# elif operator == "/":
#     hasil = angkaPertama / angkaKedua
#     print(f"Hasil dari {angkaPertama} + {angkaKedua} adalah {hasil}")

# else:
#     print("Operator tidak valid")

# data_int = int(input("masukkan angka"))

# angka = 0

# while True:
#     angka += 1
#     print(f"angka sekarang{angka}")

#     if angka == data_int:
#         print("selesai")
#         break

# sisi = 10

# count = 1
# for i in range(sisi):
#     print("*"*count)
#     count += 1

# sisi = 4
# count = 1

# while True:
#     print("*"*count)
#     count += 1

#     if count > sisi:
#         break

# sisi = 10
# count = 1
# while True:
#     if (count%2):
#         print("*"*count)
#         count += 1
#     else:
#         count += 1
#         continue

#     if count > sisi:
#         break

# sisi = 10
# count = 1
# spasi = int(sisi//2)
# while True:
#     if (count%2):
#         print(" "*spasi,"*"*count)
#         spasi -= 1
#         count += 1
#     else:
#         count += 1
#         continue

#     if count > sisi:
#         break

# while True:
#     if (count%2): 
#         spasi += 1
#         print(" "*spasi,"*"*count)
#         count -= 1
#     else:
#         count -= 1
#     if count == 0:
#         break


# sisi = 9

# spasi = sisi // 2
# for i in range(1, sisi + 1, 2):
#     # range(1, 10, 2) akan menghasilkan -> 1, 3, 5, 7, 9
#     print(" " * spasi + "*" * i)
#     spasi -= 1

# spasi = 1
# for i in range(sisi - 2, 0, -2):
#     # range(7, 0, -2) akan menghasilkan -> 7, 5, 3, 1
#     print(" " * spasi + "*" * i)
#     spasi += 1


# data_angka = [1,2,3]
# print(data_angka)

# data_range = range(0,10,2)
# print(data_range)
# data_list = list(data_range)
# print(data_list)

# data_list_for = [i**3 for i in range(0,10)] #kuadrat
# print(data_list_for)


# data_list_for_if = [i for i in range(0,10) if i%2 == 0] #genap
# print(data_list_for_if)

# data_list_for_if_ganjil = [i for i in range(0,10) if i%2 !=0 ] #ganjil
# print(data_list_for_if_ganjil)


# data = ["ocong","ucuop","paldi"]

# data_0 = data[0]
# print(f"ini adalah data 0 {data_0} ")

# panjang_data = len(data)
# print(f"panjang data adalah {panjang_data}")

# data_terakhir = data[-1]
# print(f"ini adalah data terakhir {data_terakhir}")

# print(f"data sebelum ditambah {data}")


# data.insert(1,"asep")
# data.append("apaam")
# print(f"data setelah ditambah {data}")

# data_baru = ["gataugaa","gataujuga","gsagdw"]
# data.extend(data_baru)
# print(f"data gabungan {data}")


# data[2] = "michel"
# print(f"data rubah {data}")

# data.remove("gataugaa")
# print(f"data remove {data}")

# data.pop()
# print(f"data pop {data}")




# dataAngka = [1,2,5,4,3,4,5,6,7,4,8,9,1,10]
# print(f"data angka \n{dataAngka}")

# jumlahData1 = dataAngka.count(1)
# print(f"jumlah angka 1 adalah {jumlahData1}")

# jumlahData4 = dataAngka.count(4)
# print(f"jumlah angka 4 adalah {jumlahData4}")


# data_nama = ["ocong","ucuop","paldi"]
# print(f"data nama \n{data_nama}")

# datagatau = data_nama.index("paldi")

# print(f"data paldi ada di index ke {datagatau}")

# dataAngka.sort()
# print(f"data angka terurut \n{dataAngka}")

# data_nama.sort()
# print(f"data nama terurut \n{data_nama}")

# dataAngka.reverse()
# data_nama.reverse()
# print(f"data di reverse \n{dataAngka} \n{data_nama}")



# a = ["ucup","otong","dadang"]

# b = a
# print(a)
# print(b)
# print(f"address a: {hex(id(a))} ")
# print(f"address b: {hex(id(b))} ")

# c = a.copy()
# c[0] = "ocop"
# print(c)
# print(f"address c: {hex(id(c))} ")



# data_0 = [1,2,3]
# data_1 = [4,5,6]

# data_2 = [data_0,data_1,10]
# data_2_copy = data_2.copy()

# data = data_2[0][1]
# print(f"data {hex(id(data))}")
# print(f"data addres {hex(id(data_2_copy))}")


# list1 = [1,2,3,1,5,6,5,8]


# for angka in list1:
#     print(f"ini adalah angka {angka}")


# peserta = ["uvup","otong","dadang"]

# for nama in peserta:
#     print(f"nama peserta {nama}")

# list1 = [1,2,3,1,5,6,5,8]

# for i in range(len(list1)):
#     # print(f"ini adalah index ke {i}")
#     print(f"ini adalah angka {list1[i]}")

# peserta = ["ripal","abia","jovrin","yuda"]

# for peserta1 in peserta:
#     print(f"nama peserta = {peserta1}")

# print("="*20)
# list1 = [1,2,3,1,5,6,5,8]

# i = 0
# panjang = len(list1)

# while i < panjang:
#     print(f"ini adalah angka {list1[i]}")
#     i += 1
# print("="*20)
# data = ["ucup",1,2,3,"otototo"]

# [print(f"ini adalah data {i}") for i in data]

# print("="*10,"enumerate perulangan","="*10)

# data_list = ["ucup",1,2,3,"otototo"]

# for index,data in enumerate(data):
#     print(f"index ke {index} adalah {data}")


# list_buku = []
# while True:
#     print("\n","="*10,"masukkan data buku","="*10)
#     judul = input("masukkan judul buku\t : ")
#     penulis = input("masukkan penulis buku\t : ")

#     buku_baru = [judul,penulis]
#     list_buku.append(buku_baru)

#     print("\n\n","="*10)
#     for index,buku in enumerate(list_buku): 
#         print(f"{index+1} | {buku[0]} | {buku[1]}")

#     print("\n\n","="*10,"data buku","="*10)
#     isLanjut = input("apakah anda ingin melanjutkan (y/n)")

#     if isLanjut == "n":
#         break

# print("\n\n","="*10,"PROGRAM SELESAI","="*10)



# data_dict = {
#     "cup" : "ucup",
#     "sutu" : "siti",
#     "papa" : "papi",
#     "popo" : "pipi"
# }

# LENDICT = len(data_dict)

# print(f"panjang dictionary adalah {LENDICT}")

# KEY = "sutu"
# CHECKKEY = KEY in data_dict

# print(f"apakah {KEY} ada di dictionary : {CHECKKEY}")

# print(data_dict.get("popo"))
# print(data_dict.get("gatau","key tidak ditemukan"))


# data_dict["papa"] = "papap"
# print(data_dict)

# data_dict["sep"] = "asep"
# print(data_dict)

# data_dict.update({"otong":"otong"})
# print(data_dict)

# del data_dict["papa"]
# print(data_dict)



# teman_teman = {
#     "cup" : "ucup",
#     "sutu" : "siti",
#     "papa" : "papi",
#     "popo" : "pipi",
#     "koko" : "kiki"
# }

# for teman in teman_teman:
#     print(f"key = {teman}, value = {teman_teman[teman]}")

# keys = teman_teman.keys()
# print(keys)

# for key in teman_teman.keys():
#     print(teman_teman.get(key))

# values = teman_teman.values()
# print(values)

# for value in teman_teman.values():
#     print(value)


# items = teman_teman.items()
# print(items)

# for item in teman_teman.items():
#     print(item)

# for key,value in teman_teman.items():
#     print(f"key = {key}, value = {value}")



# teman_teman1 = {
#     "cup" : "ucup",
#     "sutu" : "siti",
#     "papa" : "papi",
#     "popo" : "pipi",
#     "koko" : "kiki"
# }

# friend = teman_teman1.copy()
# print(f"teman-teman1 = {teman_teman1}\n")
# print(f"friend = {friend}\n")

# teman_teman1["cup"] = "ucupek"
# print(f"teman-teman1 = {teman_teman1}\n")
# print(f"friend = {friend}\n")


# data_sutu = friend.pop("sutu")
# print(f"data sutu = {data_sutu}\n")
# print(f"friend = {friend}\n")

# data_terakhir = friend.popitem()
# print(f"data terakhir = {data_terakhir}\n")
# print(f"friend = {friend}\n")



# import datetime 
# mahasiswa1 = {
#     "nama" : "muhamad ripaldi",
#     "nim" : "1233232",
#     "sks_lulus" : 120,
#     "beasiswa" : False,
#     "lahir" : datetime.datetime(2007,2,8)
# }

# mahasiswa2 = {
#     "nama" : "jovrin joiner",
#     "nim" : "1233231",
#     "sks_lulus" : 130,
#     "beasiswa" : False,
#     "lahir" : datetime.datetime(2007,3,7)
# }

# mahasiswa3 = {
#     "nama" : "abia darel",
#     "nim" : "1233233",
#     "sks_lulus" : 140,
#     "beasiswa" : True,
#     "lahir" : datetime.datetime(2007,9,15)
# }


# data_mahasiswa = {
#     "MAH001" : mahasiswa1,
#     "MAH002" : mahasiswa2,
#     "MAH003" : mahasiswa3
# }

# print(f"{'KEY':<6}{'Nama':<17}{'SKS':<4}{'Beasiswa':<9}{'Lahir':<10}")
# print("-"*50)

# for mahasiswa in data_mahasiswa:
#     KEY = mahasiswa
#     NAMA = data_mahasiswa[KEY]["nama"]
#     SKS = data_mahasiswa[KEY]["sks_lulus"]
#     BEASISWA = data_mahasiswa[KEY]["beasiswa"]
#     LAHIR = data_mahasiswa[KEY]["lahir"].strftime("%x")

#     print(f"{KEY:<7}{NAMA:<17}{SKS:<4}{BEASISWA:^9}{LAHIR:<10}")




# import datetime
# import os
# import string
# import random

# mahasiswa_template = {
#     "nama" : "nama",
#     "nim" : "00000000",
#     "sks_lulus" : 0,
#     "lahir" : datetime.datetime(1111,11,11)
# }

# data_mahasiswa = {}

# while True:
#     os.system("cls")
#     print(f"{"-"*20 :^20}")
#     print(f"{"SELAMAT DATANG" :^20}")
#     print(f"{"DATA MAHASISWA" :^20}")
#     print(f"{"-"*20 :^20}")

#     mahasiswa = dict.fromkeys(mahasiswa_template.keys())
#     mahasiswa["nama"] = input("masukkan nama mahasiswa : ")
#     mahasiswa["nim"] = input("masukkan nim mahasiswa : ")
#     mahasiswa["sks_lulus"] = input("masukkan sks mahasiswa : ")
#     TAHUN_LAHIR = int(input("masukkan tahun lahir (yyyy) : "))
#     BULAN_LAHIR = int(input("masukkan bulan lahir (mm) : "))
#     TANGGAL_LAHIR = int(input("masukkan tanggal lahir (dd) : "))

#     mahasiswa["lahir"] = datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)

#     KEY = "".join((random.choice(string.ascii_uppercase) for i in range(6)))
#     data_mahasiswa.update({KEY:mahasiswa})

#     print(f"\n{'KEY':<6}{'Nama':<17}{'NIM':<8}{'SKS':<10}{'Tanggal Lahir':<10}")
#     print("-"*60)

#     for mahasiswa in data_mahasiswa:
#         KEY = mahasiswa
#         NAMA = data_mahasiswa[KEY]["nama"]
#         NIM = data_mahasiswa[KEY]["nim"]
#         SKS = data_mahasiswa[KEY]["sks_lulus"]
#         LAHIR = data_mahasiswa[KEY]["lahir"].strftime("%x")

#         print(f"{KEY:<7}{NAMA:<17}{NIM:<8}{SKS:<4}{LAHIR:<10}")

#     print("\n\n")
#     isDone = input("apakah anda ingin menginput data lagi (y/n) : ")
#     if isDone == "n":
#         break

# print("\n akhir dari program")





# def hello_world(nama):
#     print(f"selamat datang di dunia {nama}")

# hello_world("ripaldi")

# def tambah(angka1,angka2,):
#     hasil = angka1 + angka2
#     print(f"hasil penjumlahannya dari {angka1} dan {angka2} adalah {hasil}")

# tambah(12,12)
# tambah(90,2)
# hello_world("abia")

# def say_hi(list_peserta):
#     data_peserta = list_peserta.copy() 
#     for peserta in data_peserta:
#         print(f"yang terhomarmat {peserta}")

# anggota_boyband = ["ripaldi","yuda","abia"]

# say_hi(anggota_boyband)




# def kuadrat(x):
#     hasil = x**2
#     return hasil

# y = kuadrat(18)
# print(f"kuadrat dari {y}")

# print(kuadrat(8))

# z = 10 + kuadrat(9)
# print(z)

# def fungsi_tambah(angka_1,angka2):
#     return angka_1 + angka2

# a = fungsi_tambah(10,8)
# print(a)

# def operasi_mtk(angka1,angka2):
#     tambah = angka1 + angka2
#     kurang = angka1 - angka2
#     kali = angka1 * angka2
#     bagi = angka1 / angka2

#     return tambah,kurang,kali,bagi

# k,l,m,n = operasi_mtk(9,6)

# print(f"hasil tambah= {k}")
# print(f"hasil kurang= {l}")
# print(f"hasil kali= {m}")
# print(f"hasil bagi= {n}")



# def say_hello(nama = "kamu"):
#     print(f"halo {nama}")

# say_hello("ripaldi")
# say_hello()

# def sapa_dia(nama,pesan = "selamat pagi"):
#     print(f"hai {nama} {pesan}")

# sapa_dia("sayang","selamat malam")
# sapa_dia("ripaldi")

# def hitung_pangkat(angka,pangkat):
#     hasil = angka**pangkat
#     return hasil

# print(hitung_pangkat(2,3))

# hasil = hitung_pangkat(pangkat=2,angka=6)
# print(hasil)

# def fungsi(input=1, input2=2, input3=3, input4=4):
#     hasil = input + input2 + input3 + input4
#     return hasil

# print(fungsi())
# print(fungsi(input3=10))    






# import os
# def header():
#     os.system("cls")
#     print(f"{"PROGRAM MENGHITUNG LUAS": ^40}")
#     print(f"{"DAN KELILING PERSEGI PANJANG": ^40}")
#     print(f"{"-"*40: ^40}")

# def input_user():
#     lebar = int(input("masukkan nilai lebar : "))
#     panjang = int(input("masukkan nilai panjang : "))

#     return lebar,panjang

# def hitung_luas(lebar,panjang):
#     return lebar*panjang

# def hitung_keliling(lebar,panjang):
#     return 2*(lebar+panjang)

# def display(message,value):
#     print(f"hasil perhitungan {message} = {value}")


# while True:

#     header()

#     LEBAR,PANJANG = input_user()
#     LUAS = hitung_luas(LEBAR,PANJANG)
#     KELILING = hitung_keliling(LEBAR,PANJANG)

#     display("luas",LUAS)
#     display("keliling",KELILING)

#     isContinue = input("apakah lanjut (y/n)? ")
#     if isContinue == "n":
#         break

# print("program selesai")






# def fungsi(parameter):
#     print(parameter)

# fungsi(1)
# fungsi("ripaldi")
# fungsi(True)

# import string

# def fungsi_dengan_hints(argument: int) -> int:
#     output = 10**argument
#     return output

# HASIL = fungsi_dengan_hints(3)
# print(HASIL)

# def display(argument:string):
#     print(argument)

# display("ripaldi")

# from doctest import OutputChecker


# def fungsiNTB(nama,tinggi,berat):
#     print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

# fungsiNTB("ripaldi",170,60)

# def fungsiNTB(data_list):
#     data = data_list.copy()
#     nama = data[0]
#     tinggi = data[1]
#     berat = data[2]
#     print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

# fungsiNTB(["abia",190,30])

# def fungsiNTB(*args):
#     nama = args[0]
#     tinggi = args[1]
#     berat = args[2]
#     print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

# fungsiNTB("jovrin",130,90)

# def tambah(*data):
#     output = 0
#     for angka in data:
#         output += angka
#     return output

# hasil = tambah(1,2,3,4,5,6,7,8,9)
# print(hasil)

# hasil = tambah(10,3,18)
# print(hasil)






# def fungsiBiasa(nama,tinggi,berat):
#     print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

# fungsiBiasa("ripaldi",170,60)

# def fungsiKwargs(**kwargs):
#     nama = kwargs["nama"]
#     tinggi = kwargs["tinggi"]
#     berat = kwargs["berat"]
#     print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

# fungsiKwargs(nama = "ripal", tinggi = 190, berat = 20)



# def math(*args,**kwargs):
#     output = 0
#     if kwargs["option"] == "tambah":
#         for angka in args:
#             output +=angka
#     elif kwargs["option"] == "kali":
#         output = 1
#         for angka in args:
#             output *=angka
#     else:
#         print("tidak ada operasi")

#     return output

# hasil = math(1,2,3,4,5, option = "tambah")
# print(f"hasil jumlah {hasil}")
# hasil = math(1,2,3, option = "kali")
# print(f"hasil kali {hasil}")







# def f_kuadrat(angka):
#     return angka**2

# print(f"hasil fungsi f_kuadrat {f_kuadrat(2)}")

# kuadrat = lambda angka: angka**2

# print(f"hasil dari lambda kuadrat {kuadrat(5)}")


# pangkat = lambda num,pow : num**pow
# print(f"hasil lambda pangkat = {pangkat(2,5)}")

# dataList = ["dudung","otong","ucup"]
# dataList.sort()
# print(f"sorted list {dataList}")


# def panjang_nama(nama):
#     return len(nama)

# dataList.sort(key=panjang_nama)
# print(f"sorted list by panjang  {dataList}")

# dataList = ["dudung","otong","ucup"]
# dataList.sort(key=lambda nama : len(nama))
# print(f"sorted list by lambda  {dataList}")


# dataAngka = [1,2,3,4,5,6,7,8,9,10,11,12]

# def kurang_dari_lima(angka):
#     return angka < 5

# data_angka_baru = list(filter(kurang_dari_lima,dataAngka))
# data_angka_baru = list(filter(lambda x:x<5,dataAngka))

# print(data_angka_baru)

# dataGenap = list(filter(lambda x:(x%2 == 0),dataAngka))
# print(dataGenap)

# dataGanjil = list(filter(lambda x:(x%2 != 0),dataAngka))
# print(dataGanjil)

# data_3 = list(filter(lambda x:(x%3 == 0),dataAngka))
# print(data_3)


# def pangkat(angka,n):
#     hasil = angka**n
#     return hasil

# dataHasil = pangkat(2,4)
# print(f"fungsi biasa {dataHasil}")


# def pangkat(n):
#     return lambda angka : angka**n

# pangkat_2 = pangkat(2)
# print(f"pangkat 2 {pangkat_2(5)}")

# pangkat_3 = pangkat(3)
# print(f"pangkat 3 {pangkat_3(3)}")
# print(f"pangkat bebas {pangkat(4)(5)}")







# nama_global = "ripaldi"

# def fungsiw():
#     print (f"fungsi menampilkan {nama_global}")

# fungsiw()


# for i in range(0,5):
#     print(f"loop {i} - {nama_global}")


# if True:
#     print(f"if menampilkan {nama_global}")


# def fungsiz():
#     nama_local = "ucup"
#     print(f"fungsi menampilkan variabel local scope {nama_local}")

# fungsiz()


# angka878 = 0
# name = "ripal"

# def ubah_angka(nilai_baru,nama_baru):
#     global angka878
#     global name
#     angka=nilai_baru
#     name=nama_baru

# print(f"angka sebelum diubah {angka878,name}")
# ubah_angka(10,"ucup")
# print(f"angka sesudah diubah {angka878,name}")

# angka = 0

# for i in range(0,5):
#     angka += i
#     angka_dummy = 0


# print(angka)
# print(angka_dummy)

# if True:
#     angka = 10
#     angka_dummy = 10

# print(angka)
# print(angka_dummy)


# print(type(angka))




# import matematika

# hasil_tambah = matematika.tambah(1,2,3,4,5)
# print(f"hasil tambah = {hasil_tambah}")

# hasil_kali = matematika.kali(1,2,3,4,5)
# print(f"hasil kali = {hasil_kali}")

# pangkat3 = matematika.pangkat(3)
# print(f"pangkat 3 = {pangkat3(3)}")

# print(f"hasil tambah = {matematika.tambah(1,2,3,4,5)}")
# print(f"hasil kali = {matematika.kali(1,2,3,4,5)}")
# print(f"pangkat 3 = {matematika.pangkat(3)(3)}")




