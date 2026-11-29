def printMenu():
    sayi = int(input("Çarpım tablosunu görmek istediğiniz sayıyı giriniz: "))

    for i in range(1, 11):
        print(sayi, "x", i, "=", sayi * i)