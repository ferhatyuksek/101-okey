
import deck
from per import Per
from stone import Stone
import stone


class Player:

    def __init__(self,name,id):
        self.name=name
        self.id = id
        self.pers:list[Per] = []
        self.stones:list[Stone] = []
        self.incomingStones:list[Stone] = []
        self.isYourTurn = None  #sira sende mi
        self.perTotal = 0  #per toplami
        self.didTakeStones = False #taş alındı mi
        self.isHandOpen=False #per açildi mi
        self.howManyDidOpenWith = 0 #kaç kişi açti
        self.score=0 #skor
        self.isPair = False #çift mi
        self.sideTakenStoneId= None #yandan alınan taş id
        

    def info(self):
        return f"""İsim:{self.name}
Taşlar: {self.stones}
"""
    
    def giveTile(self, stones:list[Stone]): #taş ver
        self.stones = stones
    #per toplami
    def persTotal(self): 
        self.perTotal = 0
        for i in self.pers:
            self.perTotal += i.stonesTotal

    #perleri göster
    def persShow(self):
        print("\n")
        for i in self.pers:
            i.show()

        if self.isPair:
            pairPiece=self.countPairs() #çift adedi / çift say
            print("\nToplam Çift Adedi: |",pairPiece,"|\n ")
        else:
            print("\nToplam: | ",self.perTotal," |\n")

    # taş per kontrol
    def stonePerControl(self,stone:Stone): 
        #Bir taş 2 perde varsa birinden çıkarır
        for i in self.pers:
            for j in i.stones:
                if stone.id == j.id:
                    self.perStoneFromInsideRemove(i,stone) #perin içinden taş çıkart

     #perin içinden taş çıkart
    def perStoneFromInsideRemove(self,per:Per,stone:Stone):
        per.discardStone(stone) #taş çıkar
        self.__removeInvalidPer()


    #perin içinden taş sil
    def __removeInvalidPer(self):  
        for i in self.pers:
            if not i.isValid:
                self.pers.remove(i) 

    #bu taş sende var mi
    def doYouHaveThisStone(self,stoneId):
        for i in self.stones:
            if stoneId == i.id:
                return i
        return None     
           
     #per oluştur
    def perCreate(self,idS):
        stones :list[Stone] = []
        for i in idS:
            stone = self.doYouHaveThisStone(i) #bu taş sende var mi
            if stone: stones.append(stone)
        per = Per(stones)
        if self.isHandOpen and self.isPair and not per.isPair: return
        if per.isValid:
            self.__adjustAsNeeded(per) #per durumuna göre çift seri düzenle
            for p in per.stones:
                self.stonePerControl(p) #taş per kontrol
            self.pers.append(per)
            countPairs =self.countPairs()
            if countPairs > 0:
                print(f"{self.name} {countPairs} adet Çift oluşturdu")
        self.persTotal() #per topla
        self.persShow() #per göster

    #per durumuna göre çift seri düzenle
    def __adjustAsNeeded(self,per:Per): 
        if per.isPair: #çift mi
            if not self.isHandOpen:
                self.isPair = True
            for i in self.pers:
                if not i.isPair:
                    self.pers.remove(i)
        else:
            if not self.isHandOpen:
                self.isPair = False
            for i in self.pers:
                if i.isPair:
                    self.pers.remove(i)      
    #taş at
    def stoneDiscard(self,stoneId): 
        discardStone = self.doYouHaveThisStone(stoneId)
        if discardStone == None: 
            return None
        
        if self.sideTakenStoneId is not None and any(s.id == self.sideTakenStoneId for s in self.stones):
            print("Yandan alınan taşı bırakmanız gerekiyor")
            return None
        if not self.isYourTurn:
            print("Sıra sizde değil")
            return None
        
        print(f"{self.name}({self.id}) taşı atiyor.")
        print(f"Attığı taş: {discardStone.color} {discardStone.number}")
        self.stonePerControl(discardStone)
        self.stones.remove(discardStone)
        
        self.isYourTurn= False
        self.didTakeStones = False     
        self.sideTakenStoneId = None
        return discardStone #atılan taş
    
    #yandan taş al
    def takeStoneFromSide(self): 
        if self.didTakeStones: return  
        if len(self.incomingStones) == 0: 
            print("Sana yandan taş gelmedi")
            return False
        takenStone = self.incomingStones.pop()
        self.stones.append(takenStone)
        self.didTakeStones = True
        self.sideTakenStoneId = takenStone.id
        print(f"{self.name} yandan taş aldı: {takenStone.color} {takenStone.number}")
        takenStone.print()
        return True
        
    #taş çek
    def pullStone(self,deck:deck.Deck): 
        if self.didTakeStones:
            print("Zaten taş çekti")
            return False
        if self.isYourTurn and len(self.stones) == 22 and not self.didTakeStones:
            print("Fazla taş zaten sizde")
            self.didTakeStones = True
            return False
        takenStone = deck.giveStone(1)
        if takenStone == None:
            return False
        self.didTakeStones = True
        self.stones.append(takenStone[0])
        if len(self.stones) > 22:
            print(f"Elinde {len(self.stones)} taş var")
        print(f"{self.name} taş çekti:" , end="")
        takenStone[0].print()
        print(f"Destede kalan taş sayisi: {deck.remainingStone()}")
        return takenStone
    
     #taş çekti mi
    def didPullStone(self):
        return self.didTakeStones   
         
    #yandan alınan taşi göster
    def showTheLastSideTakenStone(self): 
        if len(self.incomingStones) == 0:
            print("Size gelen taş yok")
            return
        print("Size gelen son taş")
        self.incomingStones[-1].print()
    
    #taş göster
    def showStones(self):
        if not self or len(self.stones) == 0:
            print("Taş yok")
            return
        groups: dict = {}
        for stone in self.stones:
            groups.setdefault(stone.color, []).append(stone)
        for color, taslar in groups.items():
            taslar.sort(key=lambda t: t.number)
        for color in sorted(groups.keys()):
            for stone in groups[color]:
                stone.print()


    #açılmış peri taşını sil
    def __removeTheStoneOfTheOpenedPer(self):
        spareStone:list[Stone] = []
        for p in self.pers:
            for s in p.stones:
                if s in self.stones:
                    spareStone.append(s)
                    self.stones.remove(s)
        
        if len(self.stones) == 0:
            self.stones = spareStone
            return False
        return True
        
    #per aç    
    def attemptToOpenHand(self,anyPlayerOpenedPair): 
        if not self.sideTakenStoneId == None:
            sequel = False
            for i in self.pers:
                for j in i.stones:
                    if j.id == self.sideTakenStoneId: #yandan alınan taş id
                        sequel = True #devam
            if not sequel: return print("Yandan alinan taşı kullanman lazim")

        if not self.didTakeStones: #taş çekti mi
            print("Önce Taş Çekmen Gerekiyor")
            return None
        if not self.isHandOpen and ((not self.isPair and self.perTotal < 10) or self.isPair and len(self.pers)<1):
            print("El açamazsin") 
            return None
        if self.isHandOpen and any(p.isPair for p in self.pers) and not anyPlayerOpenedPair:
            print("Çift açan kimse olmadığı için çift açamazsın")
            return None
        if not self.__removeTheStoneOfTheOpenedPer():
            return None
        
        self.isYourTurn = True
        self.sideTakenStoneId =None 

        if not self.isHandOpen:
            self.howManyDidOpenWith = self.perTotal
            self.isHandOpen = True
        if self.isPair:
            self.perTotal = 0
        return self.pers
    
    #skor hesapla
    def calculateScore(self):
        if self.isHandOpen:
            total = 0
            for t in self.stones:
                total += t.number
            self.score = total *2 if self.isPair else total
            return self.score
        self.score = 202
        return self.score
    
    #çiftleri say
    def countPairs(self): 
        countPair= 0
        for p in self.pers:
            if p._rule0():
                countPair +=1
        return countPair
    
    #yandan gelen taşı birak
    def dropSideStone(self):
        takenStone = self.doYouHaveThisStone(self.sideTakenStoneId)
        if takenStone == None: return print("Yandan alinan taş yok")
        self.stones.remove(takenStone)
        self.incomingStones.append(takenStone)
        self.sideTakenStoneId = None
        self.didTakeStones = False
        print("Yandan alinan taş geri bırakıldı")
        return takenStone

        










