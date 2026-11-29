import Dosyalar.hesapmakinesi as hm
import Dosyalar.oyunlar as oy
import Dosyalar.sekilcizdirme as scz
import Dosyalar.takvim as tk
import Dosyalar.ritmiksayma as rt
import Dosyalar.nothesaplama as nt
import Dosyalar.carpimtablosu as ct
import Dosyalar.bmihesaplama as bmi
import Dosyalar.dovizuygulamasi as du
import Dosyalar.sicaklikcevirme as sc

while True:
    print("\n┌────── PROJE 1 ───────┐")
    print("│  1) Hesap Makinesi   │")
    print("│  2) Oyunlar          │")
    print("│  3) Şekil Çizdirme   │")
    print("│  4) Takvim           │")
    print("│  5) Ritmik Sayma     │")
    print("│  6) Not Hesaplama    │")
    print("│  7) Çarpım Tablosu   │")
    print("│  8) Bmi Hesaplama    │")
    print("│  9) Döviz Uygulaması │")
    print("│ 10) Sıcaklık Çevirme │")
    print("│  0) Çıkış            │")
    print("└──────────────────────┘")

    secim = input("Seçiminiz: ")

    if secim == "1":
        hm.printMenu()

    elif secim == "2":
        oy.printMenu()
        
    elif secim == "3":
        scz.printMenu()

    elif secim == "4":
        tk.printMenu()

    elif secim == "5":
        rt.printMenu()

    elif secim == "6":
        nt.printMenu()

    elif secim == "7":
        ct.printMenu()

    elif secim == "8":
        bmi.printMenu()

    elif secim == "9":
        du.printMenu()

    elif secim == "10":
        sc.printMenu()

    elif secim == "0":
        print("Program kapatılıyor...")
        break

    else:
        print("Geçersiz seçim!")