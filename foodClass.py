from cmu_graphics import *
from PIL import Image
import os

class Food:
    #stucture/layout for buttonClass constructor from https://github.com/YarikHrabovets/tamagotchi/blob/main/buttonClass.py 
    def __init__(self, image, transparentImage, x, y, width, height):
        self.image = image
        self.transparentImage = transparentImage
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.step = 10
        self.direction = 1

    def drawFood(self, app):
        drawImage(self.image, self.x, self.y)

    def getFoodY(self):
        return self.y
    
    def deleteImage(self, app):
        self.image = self.transparentImage


    def update(self, app):
        if self.y != 75 and self.y != 325:
            self.y += (self.step * self.direction)
        elif (self.y + 50) == 325:
            self.direction *= -1
            self.y += (self.step * self.direction)
        elif self.y == 75:
            self.direction *= -1
            self.y += (self.step * self.direction)