class Stone:

    def __init__(self,color,number,isFakeOkey,id):
        self.color=color
        self.number=number
        self.isFakeOkey=isFakeOkey #sahte okey mi
        self.id =id
        self.isOkey=False #okey mi
        self.isIndicator = False #gösterge mi
        self.isTaken = False  #alındı mı
    
    def print(self):
        if self.isOkey:
            return print(self.id,"/ **** Okey ****|")
        label = "(Sahte Okey)" if self.isFakeOkey else  ""
        print(self.id, "/", self.color, "/", self.number, " ", label)
