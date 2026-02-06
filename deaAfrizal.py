import random as rd
welcome = "WELCOME" 

print("="*12)
print(f"=={welcome}==")
print("="*12)

u = "Y"
while u == "Y" or u == "y":
    jawabanGoa = rd.randint(1,4)
    bentuk_goa = "|_| "
    goa_kosong = [bentuk_goa] * 4

    goa = goa_kosong.copy()
    
    nama = input("masukan nama kamu : ")
    while nama == "":
        nama = input("isi dulu nama lu woi : ")
    goa[jawabanGoa - 1] = "|0_0|"
    goa_kosong = ''.join(goa_kosong)
    goa = ''.join(goa)
    print(f'''
    halo {nama} coba perhatikan goa di bawah ini
    {goa_kosong}
    ''')

    jawabanUser = int(input("menurut kamu dimanakah goa sebenarnya? [1,2,3,4] ? "))

    konfirmasi = input("apakah kamu yakin dengan jawabannu [y/n] : ")

    if konfirmasi == "y" or "Y":
        if jawabanUser == jawabanGoa:
            print(f" selamat {nama} pilihanmu adalah goa {jawabanUser} benar")
        else:
            print(f"pilihanmu adalah {goa} dan masih salah jawaban yang benar adalah {jawabanGoa}")

    u = input("masih ingin mencoba? (Y/N) : ")


kardus = ["semangka","pisang","nanas"]
print(len(kardus))

