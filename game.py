import random
from deck import Deck
from player import Player
from stone import Stone
from per import Per
class Game:
    def __init__(self,playerName1,playerName2,playerName3,playerName4):
        self.openedPers:list[Per] = [] #açilan perler
        self.deck = Deck() #deste
        self.players = [Player(playerName1,1),Player(playerName2,2),Player(playerName3,3),Player(playerName4,4)]
        self.startingTurn = random.randrange(1,5) #başlangıç sırası
        self.gameTurn = self.startingTurn #oyun sırası
        self.whoseTurn().didTakeStones = True
        self.isGameOver = False #oyun bitti mi
        for i in self.players:
            if i.id == self.startingTurn:
                i.isYourTurn = True

    #taşlari oyunculara dağit
    def dealTheTilesToPlayers(self):
        for i in self.players:
            i.stones = self.deck.giveStone(22 if i.isYourTurn else 21)
        self.startingTurn = self.startingTurn+1
        if self.startingTurn > 4: 
            self.startingTurn = 1

    #sıra kimde
    def whoseTurn(self) -> Player: 
        return self.players[self.gameTurn - 1]
    
    #taşı çıkar           
    def throwStones(self,stoneId): 
        discardedTile = self.whoseTurn().stoneDiscard(stoneId)
        if discardedTile ==None: return
        self.__gameTurnNext(discardedTile)
        
        #oyun bitti kontrolü
        if self.deck.remainingStone() <1:
            self.gameOver()

    # sıradaki oyun sırasi
    def __gameTurnNext(self, thrownStone:Stone):
        if thrownStone == None: return print("Taş gerekli") #atılan taş
        self.gameTurn +=1
        if self.gameTurn > len(self.players):
            self.gameTurn = 1
        for player in self.players:
            if player.id == self.gameTurn:
                player.isYourTurn =True
                player.incomingStones.append(thrownStone)
                print(f"Sira şimdi {player.name}")

                return player
    #taş çekti mi
    def didPullStone(self): 
        return self.whoseTurn().didPullStone()
    
    #oyuncunun taşlarını göster
    def showPlayerPieces(self): 
        self.whoseTurn().showStones()

    #yandan alınan son taşı göster
    def showSideTile(self): 
        self.whoseTurn().showTheLastSideTakenStone() #sıra kimde / yandan alınan taşı göster

     #taş çek
    def pullStone(self):
        self.whoseTurn().pullStone(self.deck)

    #yandan taş al
    def takeSideTile(self):  
        self.whoseTurn().takeStoneFromSide()

    #yandan gelen son taşı bırak    
    def dropSideStone(self):
        self.whoseTurn().dropSideStone()

    #bu taş bu oyuncuda var mı
    def doesPlayerHaveTile(self,tasId): 
         return self.whoseTurn().doYouHaveThisStone(tasId)
    
     #per oluştur
    def createPer(self,idS):
        self.whoseTurn().perCreate(idS)

     #taş per kontrol
    def stonePerControl(self,stone:Stone,player:Player):
        player.stonePerControl(stone)

    #perleri göster
    def persShow(self): 
        self.whoseTurn().persShow()
 
     #per aç
    def perOpen(self):
        player =self.whoseTurn()
        pers = player.attemptToOpenHand(any(o.isPair for o in self.players))
        if pers != None:
            for i in pers:
                self.openedPers.append(i)
            player.pers.clear()
            print("Eliniz açılmıştır")

    #açılan perleri göster   
    def openedPersShow(self): 
        print("<<<<<<<<<<<<<Acilan Perler>>>>>>>>>>>>>>>>")
        for p in self.openedPers:
            p.show()
        elAcanlar = [o for o in self.players if o.isHandOpen]
        if len(elAcanlar) >0:
            print("######## El Acanlar ###########") 
        for o in elAcanlar:
            if o.isPair:
                pairNumber =o.countPairs()
                print(f"{o.name}: {pairNumber} Çift ile açti")
            else:
                print(f"{o.name}: {o.perTotal} seri ile açti")
    #oyun bitti
    def gameOver(self): 
        
        for o in self.players:
             o.calculateScore()
        siralama = sorted(self.players, key=lambda o: getattr(o.score, "skor", 0), reverse=True)
        print("######### Liderlik Tablosu #########")
        prev_score = None
        for idx, player in enumerate(siralama, start=1):
            score = getattr(player, "skor", 0)
            if score != prev_score:
                rank = idx
                prev_score = score
            print(f"{rank}. {player.name} - {score}")
        print("####################################")
        self.isGameOver = True

    
        
        





