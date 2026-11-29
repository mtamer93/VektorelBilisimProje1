def printMenu():
    print("\n┌── Döviz Uygulaması ──┐")
    print("│  1) Dolar (USD)      │")
    print("│  2) Euro (EUR)       │")
    print("│  3) Sterlin (GBP)    │")
    print("│  0) Ana Menü         │")
    print("└──────────────────────┘")

    secim = input("Döviz türünü seçiniz: ")
    if secim != "0": 
        tl = float(input("TL miktarını giriniz: "))
        if secim == "1":
            kur = 42.50
            sonuc = tl / kur
            print("Dolar:", round(sonuc, 2), "USD")

        elif secim == "2":
            kur = 49.20
            sonuc = tl / kur
            print("Euro:", round(sonuc, 2), "EUR")

        elif secim == "3":
            kur = 56.30
            sonuc = tl / kur
            print("Sterlin:", round(sonuc, 2), "GBP")

        else:
            print("Hatalı seçim yaptınız!")
            printMenu()

    else:
        print("Ana menüye dönülüyor...")