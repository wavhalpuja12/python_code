class Players:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def playersinfo(self):
        print(f"players name is :{self.name} and age :{self.age}")
        
class cricket(Players):
    def __init__(self, name, age, playing):
        super().__init__(name,age)
        self.playing = playing
        
    def playerData(self):
        super().playersinfo()
        print(f"all players play : {self.playing}")
        
obj1 =cricket("virat",37,"cricket")
obj1.playerData()



