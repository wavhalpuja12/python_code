class Camera:
    def __init__(self):
        pass
    
    def capture(self):
        print("photo  captured")
    
class Phone:
    def __init__(self):
        pass
    def call(self):
        print("Calling contact")
class Smartphone(Camera,Phone):
    def __init__(self):
        super().__init__()
        
    def browse(self):
        super().capture()
        super().call()
        print("Browsing internet")

obj1 = Smartphone()
obj1.browse()