def printMenu():
    print("\n┌──── Şekil Çizdirme ───┐")
    print("│  1) Kare              │")
    print("│  2) Dikdörtgen        │")
    print("│  3) Üçgen             │")
    print("│  4) Ters Üçgen        │")
    print("│  5) Piramit           │")
    print("│  0) Ana Menü          │")
    print("└───────────────────────┘")

    secim = input("Seçiminiz: ")
    print()
        
    if secim == "1":
        for i in range(5):
            print("* " * 5)
        
    elif secim == "2":
        for i in range(3):
            print("* " * 8)
    elif secim == "3":
        for i in range(1, 6):
            print("* " * i)
    elif secim == "4":
        for i in range(5, 0, -1):
            print("* " * i)
    elif secim == "5":
        for i in range(1, 6):
            print(" " * (5-i) + "* " * i)
    elif secim == "0":
        print("Ana menüye dönülüyor...")
    else:
        print("Geçersiz seçim!")