def printMenu():
    kilo = float(input("Kilonuzu giriniz (kg): "))
    boy = float(input("Boyunuzu giriniz (metre): "))

    bmi = kilo / (boy ** 2)

    print("Vücut Kitle İndeksiniz:", round(bmi, 2))
    print("Durum: ", end = "")

    if bmi < 18.5:
        print("Zayıf")
    elif bmi < 25:
        print("Normal")
    elif bmi < 30:
        print("Fazla kilolu")
    else:
        print("Obezite aralığı")