def printMenu():
    print("\n┌──── Sıcaklık Çevirici ───┐")
    print("│  1) Celsius -> Fahrenheit │")
    print("│  2) Fahrenheit -> Celsius │")
    print("│  3) Celsius -> Kelvin     │")
    print("│  4) Kelvin -> Celsius     │")
    print("│  0) Ana Menü              │")
    print("└───────────────────────────┘")

    secim = input("Seçiminiz: ")
    if secim != "0":
        sicaklik = float(input("Sıcaklık değerini giriniz: "))

        if secim == "1":
            sonuc = (sicaklik * 9/5) + 32
            print("Fahrenheit:", sonuc)

        elif secim == "2":
            sonuc = (sicaklik - 32) * 5/9
            print("Celsius:", sonuc)

        elif secim == "3":
            sonuc = sicaklik + 273.15
            print("Kelvin:", sonuc)

        elif secim == "4":
            sonuc = sicaklik - 273.15
            print("Celsius:", sonuc)

        else:
            print("Hatalı seçim!")

    else:
        print("Ana menüye dönülüyor...")