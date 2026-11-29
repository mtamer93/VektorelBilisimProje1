def printMenu():
    print("Ritmik saymaya hoşgeldin,")
    baslangic = int(input("Başlangıç sayısı: "))
    bitis = int(input("Bitiş sayısı: "))
    adim = int(input("Kaçar kaçar sayalım: "))

    for i in range(baslangic, bitis + 1, adim):
        print(i, end=" ")
    print()