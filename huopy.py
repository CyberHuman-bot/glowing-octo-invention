class price:
    def __init__(self):
        self.__price = 911
    def seol(self):
        print("price", self.__price)
    def changeprice(self, val):
        self.__price = val

prico = price()
prico.seol()
prico.__price=100
prico.seol()
prico.changeprice(10000000)
prico.seol()