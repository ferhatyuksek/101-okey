
from enum import Enum
from stone import Stone

class Per:
    isValid = False #geçerli mi
    isPair = False # çift mi
    
    
    def __init__(self, stones: list[Stone]):
        self.stones = stones
        self.stonesTotal = 0   #taşlar toplamı
        self.halaGecerliMi()
        
    #taş çıkar
    def discardStone(self,stone:Stone): 
        self.stones.remove(stone)
        self.halaGecerliMi()

    
    #göster
    def show(self): 
            nums = []
            colors = []
            for i in self.stones:
                if getattr(i, "isOkey", False):
                    nums.append("O")
                    colors.append("Okey")
                else:
                    nums.append(str(getattr(i, "number", "")))
                    colors.append(str(getattr(i, "color", "")))

            # kutu genişliğini belirle (minimum genişlik ile büyütüldü)
            min_width = 6
            widths = [max(min_width, len(n), len(r)) for n, r in zip(nums, colors)]

            top_parts = []
            upper_parts = []
            lower_parts = []
            bottom_parts = []
            for n, r, w in zip(nums, colors, widths):
                top_parts.append("┌" + "─" * w + "┐")
                upper_parts.append("│" + n.center(w) + "│")   # sayı üstte
                lower_parts.append("│" + r.center(w) + "│")   # renk altta
                bottom_parts.append("└" + "─" * w + "┘")

            print(" ".join(top_parts))
            print(" ".join(upper_parts))
            print(" ".join(lower_parts))
            print(" ".join(bottom_parts))

    def halaGecerliMi(self):
        self.__perTotal()
        
        self.isValid = False #geçerli mi
        if self._rule0():
            self.isValid =True
            return 
        if not self.__rule1(): return
        self.isValid =self.__rule2()
        if self.isValid: return       
        self.isValid =self.__rule3()
        if self.isValid: return  
        
    #kural 0
    def _rule0(self):
        if len(self.stones) == 2:
            for i in self.stones:
                if i.isOkey: return True
            if self.stones[0].color == self.stones[1].color:
                if self.stones[0].number == self.stones[1].number:
                    self.isPair = True
                    return True
            return False
        
    #kural 1
    def __rule1(self):
        if len(self.stones) < 3:
            print("Per en az 3 taş olmali")
            return False    
        return True    
    
    #kural 2
    def __rule2(self): 
        numbers = []
        colors = []
        for i in self.stones:
            if i.isOkey: continue
            colors.append(i.color)
            numbers.append(i.number)
        firstNumber = None
        for i in numbers:
            if firstNumber ==None: firstNumber = i
            if firstNumber != i: return False
        for i in range(len(colors)):
            for j in range(len(colors)):
                if i == j: continue
                if colors[i] == colors[j]: return False
                    
        return True
    
    def __rule3(self): #kural 3
        firstColor = None #ilk renk
        for i in self.stones:
            if i.isOkey: continue
            if firstColor ==None:
                firstColor = i.color
            else:
                if firstColor != i.color: return False
        numbers = []
        for i in range(len(self.stones)):
            if self.stones[i].isOkey:
                if i == 0:
                    if self.stones[i+1].number<self.stones[i+2].number:
                        numbers.append(self.stones[i+1].number-1)
                    else:
                        numbers.append(self.stones[i+1].number+1)
                elif i != 0 and i != len(self.stones)-1:
                    if self.stones[i-1].number>self.stones[i+1].number:
                        numbers.append(self.stones[i+1].number+1)
                    else:
                        numbers.append(self.stones[i+1].number-1)
                elif i == len(self.stones)-1:
                    if self.stones[i-1].number<self.stones[i-2].number:
                        numbers.append(self.stones[i-1].number-1)
                    else:
                        numbers.append(self.stones[i-1].number+1)
            else:
                numbers.append(self.stones[i].number)                 
        if len(numbers)<3: return False
        artan = numbers[0] == numbers[1]-1 
        for i in range(len(numbers)):
            if i == len(numbers)-1: return True
            if artan:
                if numbers[i] != numbers[i+1]-1: return False
            else:
                 if numbers[i] != numbers[i+1]+1: return False
                
        return True
           
    #per toplam
    def __perTotal(self): 
        self.stonesTotal = 0
        n = len(self.stones)

        for i in range(n):
            tas = self.stones[i]

            if tas.isOkey:
                if i == 0:
                    atama= self.stones[i+1].number -1
                elif i == n -1:
                    atama = self.stones[i-1].number +1
                else:
                    atama = self.stones[i -1].number +1
                self.stonesTotal += atama
            else:
                self.stonesTotal+= tas.number
     
   
    