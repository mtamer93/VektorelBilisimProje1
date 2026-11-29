import datetime
def printMenu():
    bugun = datetime.date.today()
    print("Bugünün tarihi:", bugun.strftime("%d.%m.%Y"))