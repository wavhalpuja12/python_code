class Device:
    def __init__(self):
        print("Device initialized")

    def info(self):
        print("General device info")

class Camera(Device):  # Multilevel starts here
    def __init__(self):
        super().__init__()
        print("Camera initialized")

    def capture(self):
        print("Capturing photo...")

class Phone(Device):  # Another branch
    def __init__(self):
        super().__init__()
        print("Phone initialized")

    def call(self):
        print("Making a call...")

class SmartPhone(Camera, Phone):  # Hybrid inheritance
    def __init__(self):
        Camera.__init__(self)  # Explicitly call both parent constructors
        Phone.__init__(self)
        print("SmartPhone initialized")

    def smart_feature(self):
        print("Using smart features...")
        self.info()     # From Device
        self.capture()  # From Camera
        self.call()     # From Phone
        
s = SmartPhone()
s.smart_feature()  