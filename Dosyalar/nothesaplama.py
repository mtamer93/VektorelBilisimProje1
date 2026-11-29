def printMenu():
    vize = float(input("Vize notunu girin: "))
    final = float(input("Final notunu girin: "))

    ortalama = (vize * 0.4) + (final * 0.6)

    print("Ortalamanız:", ortalama)

    if ortalama >= 50:
        print("Durum: Geçtiniz!")
    else:
        print("Durum: Kaldınız!")