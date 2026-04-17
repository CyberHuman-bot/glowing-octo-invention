class ham:
    def __init__(self,taste=0):
        self.taste = taste
    def __str__(self):
        return "hi, {0}".format(self.taste)
hm=ham(0)
hm1=ham(7)
print(hm, hm1)