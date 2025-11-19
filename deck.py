import random

from stone import Stone


class Deck:
    colors=["Siyah", "Kirmizi", "Mavi", "Sari"] #renkler 
    numbers=list(range(1,14)) #sayilar
    
    

    def __init__(self):
        self.deck:list[Stone]= []
        self.__createDeck() #deste oluştur
        self.shuffle() #karıştır
        self.__setTheIndicator() #gösterge belirle
        self.__setOkey() #okey belirle

    #deste oluştur
    def __createDeck(self):
        idD = 0
        for i in range(2):
            for color in self.colors:
                for value in self.numbers:
                    self.deck.append(Stone(color,value,False,idD))
                    idD= idD+1
        idD+= 1
        self.deck.append(Stone('Sahte Okey', -1,True,idD))
        idD+= 1
        self.deck.append(Stone('Sahte Okey', -1,True,idD))
        print("Taş Sayısı: ",len(self.deck))

    #karıştır
    def shuffle(self):
        random.shuffle(self.deck)
        print("Deste Kariştirildi")

    #sahe okey atama
    def __fakeOkeyAssignment(self,okey:Stone):
        for i in self.deck:
            if i.isFakeOkey:
                i.number = okey.number
                i.color = okey.color
                
    #gösterge belirle
    def __setTheIndicator(self):
        validStone: list[Stone] = [stone for stone in self.deck if stone.number != -1]
        indicator = random.choice(validStone)
        indicator.isIndicator = True
        indicator.isTaken = True
        print("Gösterge Belirlendi: ",indicator.number, " ",indicator.color)
        return indicator
    
    #taş bul 
    def findStone(self, color, number):
        for i in self.deck:
            if i.color == color and i.number == number:
                return i
        return None
    #taş bul id
    def findStoneId(self,id):
        for i in self.deck:
            if i.id ==id:
                return i
            
    #okey belirle    
    def __setOkey(self):
        for i in self.deck:
            if i.isIndicator:
              numberOkey = i.number+1
              if numberOkey == 14:
                  numberOkey = 1
              okey = self.findStone(i.color,numberOkey)
              print("Okey Belirlendi: ",okey.number, " ",okey.color)
              okey.isOkey = True
              for j in self.deck:
                  if j.isIndicator:
                      j.number = okey.number
                      j.color = okey.color
              self.__fakeOkeyAssignment(okey) #sahte okey atama
              return okey
            
    #okey getir       
    def gettheOkey(self):
        for i in self.deck:
            if i.isOkey:
                print("Okey: ",i.color,i.number)
                return i
            
    #gösterge getir
    def getTheIndicator(self):
        for i in self.deck:
            if i.isIndicator:
                print("Gösterge: ",i.color,i.number)
                return i
    #taş ver        
    def giveStone(self, count):
        validStone = [stone for stone in self.deck if not stone.isTaken]
        if count > len(validStone):
            print("Taş Kalmadi")
            return None
        selectedStone = random.sample(validStone, count)
        for tas in selectedStone:
            tas.isTaken = True
        return selectedStone
    
    #kalan taş    
    def remainingStone(self):
        return len([s for s in self.deck if not s.isTaken])
    




    