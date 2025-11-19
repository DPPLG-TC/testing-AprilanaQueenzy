# tebak angka menggunakan
# 1. while True
# 2. Conditional
# 3. Break & Continue
# tebak angka akan berakhir ketika penggunanya melebihi limit, tidak boleh lebih dari 5x

import os,time,random

while True:
    print("Tebak Angka!")
    print("-- Rule --")
    print("Kekurangan! Ketika angka terlalu sedikit dari target")
    print("Kelebihan! Ketika angka terlalu banyak dari target")
    print("-- Rule --")
    print("1. Main")
    print("2. Keluar")
    cois = int(input("= "))
    if cois == 1:
        print("Let's Play!")
        tebak = random.randint(1,10)
        angka = 0
        print("Kamu punya 5 kali percobaan")
        while True:
            print(f"Percobaan ke: {angka + 1}")
            if angka == 5:
                print("Kamu kalah!😭")
                print("Angka yang benar adalah =", tebak)
                time.sleep(4)
                os.system("cls")
                break
            masuk = int(input("Tebak angkanya! = "))
            if masuk == tebak:
                print("yee ketebak!🤣")
                print("angkanya adalah =", tebak)
                time.sleep(2)
                os.system("cls")
                break
            # jika masuk kurang dari tebak, outputnya "tambahin lagi!"
            # jika masuk lebih dari tebak, outputnya "kurangin lagi!"
            elif masuk < tebak:
                print("tambahin lagi!👆")
            elif masuk > tebak:
                print("kurangin lagi!👇")
            angka = angka + 1
    elif cois == 2:
        print("Papay!❤️")
        time.sleep(3)
        os.system("cls")
        break
    else:
        print("Salah input!")