from cmu_graphics import *
from PIL import Image
import os

class Button:
    #stucture/layout for buttonClass constructor from https://github.com/YarikHrabovets/tamagotchi/blob/main/buttonClass.py 
    def __init__(self, x, y, width, height, text, buttonColor, borderColor, textColor, textSize):
        self.x = x
        self.y = y
        self.width = width
        self.height = height 
        self.text = text
        self.textSize = textSize
        self.buttonColor = buttonColor
        self.borderColor = borderColor
        self.textColor = textColor

    def drawButton(self, app):
        drawRect(self.x, self.y, self.width, self.height, fill=self.buttonColor, border=self.borderColor)
        labelX = self.x + self.width // 2
        labelY = self.y + self.height // 2
        drawLabel(self.text, labelX, labelY, fill=self.textColor, font='monospace', bold=True, size=self.textSize)

    def getButtonX(self):
        return self.x
    
    def getButtonY(self):
        return self.y
    
    def getHeight(self):
        return self.height
    
    def getWidth(self):
        return self.width
    
class ButtonImage:
    def __init__(self, x, y, width, height, image, buttonColor):
        self.x = x
        self.y = y
        self.width = width
        self.height = height 
        self.image = image
        self.buttonColor = buttonColor

    def drawButtonImage(self, app):
        drawRect(self.x, self.y, self.width, self.height, fill=self.buttonColor)
        imageX = self.x + self.width//5
        imageY = self.y + self.height//8
        drawImage(self.image, imageX, imageY)

    def getButtonImageX(self):
        return self.x
    
    def getButtonImageY(self):
        return self.y