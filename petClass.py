from cmu_graphics import *

class Pet:
    def __init__(self, x, y, name, image):
        self.x = x
        self.y = y
        self.dx = 5
        self.dy = 5
        self.name = name
        self.image = image
        self.age = 0
        self.health = 0
        self.hunger = 0
        self.happiness = 0
        self.roomBackground = None
        self.step = 5
        self.direction = 1

    def drawPet(self, app):
        drawImage(self.image, self.x, self.y)
        #drawImage(self.image, 150, 250)

    def drawPetInBathroom(self, app):
        drawImage(self.image, 200, 300)

    def drawPetInHospitalRoom(self, app):
        drawImage(self.image, 85, 280)

    def addPetX(self, xAddition):
        self.x += xAddition

    def addPetY(self, yPosition):
        self.y += yPosition

    def getPetX(self):
        return self.x
    
    def setPetX(self, x):
        self.x = x

    def setPetY(self, y):
        self.y = y
    
    def getPetY(self):
        return self.y
    
    #def setPetName(self):
    #    self.name = 

    def getPetName(self):
        return self.name
        
    def __repr__(self):
        return f"Your pet's name is {self.name}!"
    
    def update(self, app):
        if self.x != 60 and self.x != 280:
            self.x += (self.step * self.direction)
        elif self.x == 280:
            self.direction *= -1
            self.x += (self.step * self.direction)
        elif self.x == 60:
            self.direction *= -1
            self.x += (self.step * self.direction)