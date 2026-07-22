#/usr/bin/env python
#-*-coding: utf-8-*-

import random

SIZE = 10

class Boat:
    def __init__(self,name,length):
        self.name = name
        self.length = length
        self.positions = []
        self.touched = set()
        
    def touch(self,position):
        self.touched.add(position)
        
    def is_cast (self) :
        return len(self.touched) == self.length
    
class Grids :
    def __init__(self):
        self.boats = []
        self.shot = {}
		
    def add_boat(self,boat):
        
        while True:
            
            horizontal = random.choice([True,False])
            
            if horizontal:
                lign = random.randint(0,9)
                column = random.randint(0, 10 - boat.length)
                
                positions = [(lign, column + i) for i in range(boat.length)]
                
            else:
                lign = random.randint(0, 10 - boat.length)
                column = random.randint(0, 9)
                
                positions = [(lign + i, column) for i in range(boat.length)]
                
            empty = True
            
            for n in self.boats:
                if set(positions) & set(n.positions):
                    empty = False
                    
            if empty:
                boat.positions = positions
                self.boats.append(boat)
                break
                
    def fire(self, position):
        
        if position in self.shot:
            return "Déja tiré"
        
        for boat in self.boats:
            
            if position in boat.positions:
                boat.touch(position)
                
                if boat.is_cast():
                    self.shot[position] = "C"
                    return f"🎉 Vous avez coulé le {boat.name} ! 👻 "
                
                self.shot[position] = "T"
                return "🎯 Touché !"
            
        self.shot[position] = "M"
        return "🤪 Loupé !"
    
    def all_cast(self):
        return all(boat.is_cast() for boat in self.boats)

    def display(self):
     
        lettres  = "ABCDEFGHIJ"
        
        print("\n   | " + " | ".join(lettres),end=" |\n")
        
        for i in range(SIZE):
            
            print(f"{i+1:2}", end=" |")
            
            for j in range(SIZE):
                case = " ."
                if (i, j) in self.shot:
                    if self.shot[(i,j)] == "M":
                        case = " o"
                    elif self.shot[(i,j)] == "T":
                        case = " X"
                    elif self.shot[(i,j)] == "C":
                         case = " #"
						
                print(case, end=" |")
            
            print()


class Game:
    
    def __init__(self):
        
        self.grid = Grids()
        
        fleet = [
            ("aircraft_carrier",5),
            ("Cruiser",4),
            ("Destoyer",3),
            ("Submarine",3),
            ("Torpedo",2)
        ]
        
        for name,length in fleet:
            self.grid.add_boat(Boat(name,length))
            
    def convert(self, text):
        
        text = text.upper()
        
        if len(text) < 2:
            return None
        colunm = ord(text[0]) - ord('A')
        
        try :
            lign = int(text[1:]) -1
        except :
            return None
        
        if 0<= lign<10 and 0<= colunm<10:
            return (lign,colunm)
        
        return None
    
    def play(self):
        
        print("     ======== ⚓ BATAILLE NAVALE ⚓ ========")
        
        while True:
            
            self.grid.display()
            
            shot = input("\nCoordonnée du tir 🚀 (ex A5) : ")
            
            position = self.convert(shot)
            
            if position is None:
                print("Coordonnées invalides.")
                continue
                
            result = self.grid.fire(position)
            
            print(result)
            
            if self.grid.all_cast():
                
                self.grid.display()
                
                print("===================================")
                print("Tous les 🚢 navires sont coulés ! 💥")
                print(" 🎊 🏆 Vous avez gagné ! 🎊 ")
                print("===================================")
                
                break
                
if __name__ == "__main__":
    game = Game()
    game.play()
    
    
    
    
    