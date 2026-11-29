import math
def printMenu():
    print("\n┌─── Hesap Makinesi ───┐")
    print("│  1) Toplama          │")
    print("│  2) Çıkarma          │")
    print("│  3) Çarpma           │")
    print("│  4) Bölme            │")
    print("│  5) Üs Alma          │")
    print("│  6) Karenin Alanı    │")
    print("│  7) Karenin Çevresi  │")
    print("│  8) Dairenin Alanı   │")
    print("│  9) Dairenin Çevresi │")
    print("│  0) Ana Menü         │")
    print("└──────────────────────┘")

    secim = input("Seçiminiz: ")
    
    if secim == "1":
        sayi1 = int(input("İlk sayıyı giriniz: "))
        sayi2 = int(input("İkinci sayıyı giriniz: "))
        toplam = sayi1 + sayi2
        print("Toplama işlemi sonucu:", toplam)
    elif secim == "2":
        sayi1 = int(input("İlk sayıyı giriniz: "))
        sayi2 = int(input("İkinci sayıyı giriniz: "))
        cikarma = sayi1 - sayi2
        print("Çıkarma işlemi sonucu:", cikarma)
    elif secim == "3":
        sayi1 = int(input("İlk sayıyı giriniz: "))
        sayi2 = int(input("İkinci sayıyı giriniz: "))
        carpma = sayi1 * sayi2
        print("Çarpma işlemi sonucu:", carpma)
    elif secim == "4":
        sayi1 = int(input("İlk sayıyı giriniz: "))
        sayi2 = int(input("İkinci sayıyı giriniz: "))
        bolme = sayi1 / sayi2
        print("Bölme işlemi sonucu:", bolme)
    elif secim == "5":
        sayi1 = int(input("Taban sayısını giriniz: "))
        sayi2 = int(input("Üs sayısını giriniz: "))
        usIslemi = sayi1 ** sayi2
        print(f"{sayi1} üzeri {sayi2}:", usIslemi)
    elif secim == "6":
        sayi1 = int(input("Karenin kenar uzunluğunu giriniz: "))
        alan = sayi1 * sayi1
        print("Karenin alanı:", alan)
    elif secim == "7":
        sayi1 = int(input("Karenin kenar uzunluğunu giriniz: "))
        cevre = sayi1 * 4
        print("Karenin çevresi:", cevre)
    elif secim == "8":
        sayi1 = int(input("Dairenin yarıçap uzunluğunu giriniz: "))
        alan = math.pi * sayi1 * sayi1
        print("Dairenin alanı:", alan)
    elif secim == "9":
        sayi1 = int(input("Dairenin yarıçap uzunluğunu giriniz: "))
        cevre = math.pi * sayi1 * 2
        print("Dairenin çevresi:", cevre)
    elif secim == "0":
        print("Ana menüye dönülüyor...")
    else:
        print("Geçersiz seçim!")