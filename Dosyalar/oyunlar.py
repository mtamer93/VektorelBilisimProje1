import random
def printMenu():
    print("\n┌──────── Oyunlar ────────┐")
    print("│  1) Sayı Tahmin Oyunu   │")
    print("│  2) Taş Kağıt Makas     │")
    print("│  3) Zar Atma Oyunu      │")
    print("│  4) Kelime Tahmin Oyunu │")
    print("│  0) Ana Menü            │")
    print("└─────────────────────────┘")

    secim = input("Seçiminiz: ")
    if secim == "1":
        sayi_tahmin()
        
    elif secim == "2":
        tas_kagit_makas()

    elif secim == "3":
        zar_oyunu()

    elif secim == "4":
        kelime_oyunu()

    elif secim == "0":
        print("Ana menüye dönülüyor...")

    else:
        print("Geçersiz seçim!")

def sayi_tahmin():
    sayi = random.randint(1, 100)
    hak = 7

    print("\n1 ile 100 arasında sayı tuttum!")

    while hak > 0:
        tahmin = int(input("Tahmininiz: "))

        if tahmin == sayi:
            print("Tebrikler! Kazandınız!")
            return
        elif tahmin < sayi:
            print("Daha büyük bir sayı söyleyin.")
        else:
            print("Daha küçük bir sayı söyleyin.")

        hak -= 1
        print("Kalan hak:", hak)

    print("Kaybettiniz! Sayı:", sayi)

def tas_kagit_makas():
    secenekler = ["taş", "kağıt", "makas"]

    bilgisayar = random.choice(secenekler)

    oyuncu = input("Taş, kağıt veya makas: ").lower()

    if oyuncu not in secenekler:
        print("Geçersiz seçim!")
        return

    print("Bilgisayar:", bilgisayar)

    if oyuncu == bilgisayar:
        print("Berabere!")
    elif (oyuncu == "taş" and bilgisayar == "makas") or \
         (oyuncu == "kağıt" and bilgisayar == "taş") or \
         (oyuncu == "makas" and bilgisayar == "kağıt"):
        print("Kazandınız!")
    else:
        print("Kaybettiniz!")

def zar_oyunu():
    input("Zar atmak için ENTER'a basın...")

    oyuncu = random.randint(1, 6)
    bilgisayar = random.randint(1, 6)

    print("Sizin zarınız:", oyuncu)
    print("Bilgisayarın zarı:", bilgisayar)

    if oyuncu > bilgisayar:
        print("Kazandınız!")
    elif oyuncu < bilgisayar:
        print("Kaybettiniz!")
    else:
        print("Berabere!")

def kelime_oyunu():
    kelimeler = ["python", "bilgisayar", "klavye",
                 "ekran", "program"]

    kelime = random.choice(kelimeler)
    hak = 6
    tahminler = []

    while hak > 0:
        gorunum = ""

        for harf in kelime:
            if harf in tahminler:
                gorunum += harf + " "
            else:
                gorunum += "_ "

        print("\nKelime:", gorunum)

        if all(harf in tahminler for harf in kelime):
            print("Tebrikler! Kelimeyi buldunuz.")
            return

        harf = input("Bir harf girin: ").lower()

        if len(harf) != 1 or not harf.isalpha():
            print("Tek bir harf girin!")
            continue

        if harf in tahminler:
            print("Bu harfi zaten denediniz!")
            continue

        tahminler.append(harf)

        if harf not in kelime:
            hak -= 1
            print("Yanlış! Kalan hak:", hak)

    print("Kaybettiniz! Kelime:", kelime)