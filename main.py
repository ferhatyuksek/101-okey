
from stone import Stone
from player import Player

if __name__ == "__main__":
    from game import Game

    game = Game("Ferhat", "Mehmet", "Şerif", "Ali")
    game.dealTheTilesToPlayers()
    while not game.isGameOver:
        sira = game.whoseTurn()
        print("---------------- ","Sıra şimdi: ",sira.name," ----------------")
        print("1 - Taş Çek")
        print("2 - Taşlarimi Göster")
        print("3 - Taş At (Taş idsi ile)")
        print("4 - Bana Gelen Taş")
        print("5 - Yandan Taş Al")
        print("6 - Per Oluştur id ile")
        print("7 - Perleri Göster")
        print("8 - Elini Aç")       
        print("9 - Açılan Perler")   
        print("10 - Yandan alinan taşi birak")   
        secim = input("Seçiminiz:")

        if secim == "1":
            game.pullStone()

        elif secim == "2":
            game.showPlayerPieces()

        elif secim == "3":
            if not game.didPullStone(): continue
            tasId = int(input("Taş Id:"))
            atilanTas = game.doesPlayerHaveTile(tasId) #bu taş bu oyuncuda var mı
            if atilanTas != None:
                game.throwStones(tasId)

        elif secim == "4":
            game.showSideTile()

        elif secim == "5":
            game.takeSideTile()

        elif secim == "6":
            print("Yan yana gelecek taşları idleri ile yazın arada boşluk bırkarak")
            try:
                stoneInput = input("Taş Id:")
            except ValueError:
                print("Geçerli id girin")
            stoneList = stoneInput.strip().split(" ")
            stones = []
            for i in stoneList:
                stones.append(int(i))
            
            game.createPer(stones)
        
        elif secim == "7":
            game.persShow()
        
        elif secim == "8":
            game.perOpen()

        elif secim == "9":
            game.openedPersShow()

        elif secim == "10":
            game.dropSideStone()