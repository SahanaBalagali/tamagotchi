from cmu_graphics import *
from PIL import Image
import os, pathlib
from buttonClass import Button, ButtonImage
from randomFunctions import distance
from petClass import Pet
from foodClass import Food
import random


#See: https://pillow.readthedocs.io/en/stable/reference/Image.html 

def onAppStart(app):
    #all images from https://www.pinterest.com/
    app.image = CMUImage(Image.open('pinkbackground.jpg'))
    app.image2 = CMUImage(Image.open('background.jpg'))
    app.image4 = CMUImage(Image.open('bluebackground.jpg'))
    image55 = Image.open('cinnamarol1.png')
    app.image5 = CMUImage(image55.resize((70, 70)))
    image66 = Image.open('frog1clearsmall.png')
    app.image6 = CMUImage(image66.resize((70,70)))
    image77 = Image.open('mymelody1clearsmall.png')
    app.image7 = CMUImage(image77.resize((70,70)))
    image88 = Image.open('totoro1clearsmall.png')
    app.image8 = CMUImage(image88.resize((70,70)))
    app.image9 = CMUImage(Image.open('peachbackground.jpg'))
    app.image10 = CMUImage(Image.open('yellowbackground.jpg'))
    image11 = Image.open('foodicon.png')
    app.image11 = CMUImage(image11.resize((45,45)))
    image12 = Image.open('washicon2.png')
    app.image12 = CMUImage(image12.resize((45, 45)))
    image13 = Image.open('gameicon.png')
    app.image13 = CMUImage(image13.resize((45, 45)))
    image14 = Image.open('healthicon.png')
    app.image14 = CMUImage(image14.resize((45,45)))
    image15 = Image.open('sickicon.png')
    app.image15 = CMUImage(image15.resize((45, 45)))
    image16 = Image.open('cakeicon.png')
    app.image16 = CMUImage(image16.resize((80, 80)))
    image17 = Image.open('appleicon.png')
    app.image17 = CMUImage(image17.resize((80, 80)))
    image18 = Image.open('eggicon.png')
    app.image18 = CMUImage(image18.resize((80, 80)))
    image19 = Image.open('burgericon.png')
    app.image19 = CMUImage(image19.resize((80, 80)))
    image20 = Image.open('fruitsicon.png')
    app.image20 = CMUImage(image20.resize((80, 80)))
    image21 = Image.open('coffeeicon.png')
    app.image21 = CMUImage(image21.resize((80, 80)))
    image22 = Image.open('transparent.png')
    app.image22 = CMUImage(image22.resize((80, 80)))
    image23 = Image.open('bathroom2.jpg')
    app.image23 = CMUImage(image23.resize((400, 400)))
    image24 = Image.open('soap.png')
    app.image24 = CMUImage(image24.resize((70, 50)))
    app.soap = CMUImage(image24.resize((70, 50)))
    image25 = Image.open('hospitalreal.jpg')
    app.image25 = CMUImage(image25.resize((400,400)))
    image26 = Image.open('syringe.png')
    app.syringe = CMUImage(image26.resize((90, 90)))
    

    cBackground = Image.open('cbackground.png')
    app.cBackground = CMUImage(cBackground.resize((300, 250)))
    app.cBackgroundBig = CMUImage(cBackground.resize((400,400)))
    fBackground = Image.open('fbackground.png')
    app.fBackground = CMUImage(fBackground.resize((300, 250)))
    app.fBackgroundBig = CMUImage(fBackground.resize((400, 400)))
    mBackground = Image.open('mbackground.png')
    app.mBackground = CMUImage(mBackground.resize((300, 250)))
    app.mBackgroundBig = CMUImage(mBackground.resize((400, 400)))
    tBackground = Image.open('tbackground.png')
    app.tBackground = CMUImage(tBackground.resize((300, 250)))
    app.tBackgroundBig = CMUImage(tBackground.resize((400, 400)))

    
    #creates instances of buttons from button class for different screens
    app.backgroundImage = None
    app.backgroundImageBig = None
    app.transparentBG = app.image22
    app.startButton = Button(100, 200, 90, 30, 'START', 'green', 'green', 'black', 12)
    app.helpButton = Button(210, 200, 90, 30, 'HELP', 'green', 'green', 'black', 12)
    app.eggRevealButton = Button(52, 130, 300, 140, 'REVEAL MY PET!', 'darkRed', 'darkRed', 'white', 18)
    app.foodButton = ButtonImage(15, 10, 85, 56, app.image11, 'lightblue')
    app.washButton = ButtonImage(157.2, 10, 85, 56, app.image12, 'lightblue')
    #app.gameButton = ButtonImage(315, 10, 70, 56, app.image13, 'lightblue')
    #app.healthButton = ButtonImage(315, 10, 70, 56, app.image14, 'lightblue')
    app.sickButton = ButtonImage(300, 10, 85, 56, app.image15, 'lightblue')
    app.pongButton = Button(30, 125, 150, 150, 'PONG', 'crimson', 'crimson', 'white', 30)
    app.tictactoeButton = Button(220, 125, 150, 150, 'TIC TAC', 'crimson', 'crimson', 'white', 30)
    app.soapButton = Button(20, 20, 106, 70, 'SOAP', 'paleVioletRed', 'mediumVioletRed', 'black', 25)
    app.showerButton = Button(146, 20, 106, 70, 'SHOWER', 'paleVioletRed', 'mediumVioletRed', 'black', 21)
    app.washStopButton = Button(272, 20, 106, 70, 'STOP', 'paleVioletRed', 'mediumVioletRed', 'black', 25)
    app.injectButton = Button(95, 68, 90, 42, 'INJECT', 'lightBlue', 'cadetBlue', 'black', 22)
    app.doneButton = Button(215, 68, 90, 42, 'DONE', 'lightBlue', 'cadetBlue', 'black', 22)

    app.foodBanner = Button(75, 50, 250, 45, '~Food Shop~', 'white', 'white', 'darkblue', 25)
    app.cakeIcon = ButtonImage(50, 120, 95, 95, app.image16, 'lightgreen')
    app.cake = app.image16
    app.appleIcon = ButtonImage(255, 120, 95, 95, app.image17, 'lightgreen')
    app.apple = app.image17
    app.eggIcon = ButtonImage(153, 120, 95, 95, app.image18, 'lightgreen')
    app.egg = app.image18
    app.burgerIcon = ButtonImage(50, 245, 95, 95, app.image19, 'lightgreen')
    app.burger = app.image19
    app.fruitsIcon = ButtonImage(153, 245, 95, 95, app.image20, 'lightgreen')
    app.fruits = app.image20
    app.coffeeIcon = ButtonImage(255, 245, 95, 95, app.image21, 'lightgreen')
    app.coffee = app.image21
    
    app.count = 1
    app.text1 = ''
    app.text2 = ''
    app.question = ''
    app.eggs = [app.image5, app.image6, app.image7, app.image8] # put back the eggs in the list
    app.backgrounds = [app.cBackground, app.fBackground, app.mBackground, app.tBackground]
    app.backgroundsBig = [app.cBackgroundBig, app.fBackgroundBig, app.mBackgroundBig, app.tBackgroundBig]
    app.egg = None # this is the variable to feed into a petClass function
    app.indexOfEgg = 0
    app.petName = ''
    app.petType = '' # this is the variable to feed into a petClass function
    app.pet = None
    app.currentFood = None
    app.soapX = 79
    app.soapY = 140
    app.soapBoolean = False
    app.showerBoolean = False
    app.syringeX = 140
    app.syringeY = 89
    app.syringeBoolean = False
    
    spritestrip = Image.open('waterspritestrip.png')
    app.sprites = []
    for i in range(5):
        sprite = CMUImage(spritestrip.crop((10+400*i, 0, 410+400*i, 400)))
        app.sprites.append(sprite)

    app.spriteCounter = 0
    app.stepsPerSecond = 5

    

egg = None
listOfEggs = []
indexOfEgg = 0
petName = ''
backgrounds = []
backgroundsBig = []
petImage = None

#-------------------------------------------------------------------------------
def welcome_redrawAll(app):
    drawImage(app.image2, app.width*0, app.height*0)
    drawLabel("~Tamagotchi~", app.width/2, app.height/2.5, size=50, font='monospace', bold=True)
    app.startButton.drawButton(app.startButton)
    app.helpButton.drawButton(app.helpButton)

def welcome_onMousePress(app, mouseX, mouseY):
    startx1 = app.startButton.getButtonX() 
    starty1 = app.startButton.getButtonY()
    # change 90 and 60 if you change the position of the button
    # checks if mouse pointer is on the button
    if mouseX > startx1 and mouseX < startx1 + 90 and mouseY > starty1 and mouseY < starty1 + 30: #manually wrote in self.width and self.height
        setActiveScreen('eggGenerator')

    helpx1 = app.helpButton.getButtonX()
    helpy1 = app.helpButton.getButtonY()
    # change 90 and 60 if you change the position of the button
    # checks if mouse pointer is on the button
    if mouseX > helpx1 and mouseX < helpx1 + 90 and mouseY > helpy1 and mouseY < helpy1 + 30: #manually wrote in self.width and self.height
        setActiveScreen('help')

# sets the screen to rooms if the space bar is pressed
# need to mention this is a feature in the help manual so if the user is a repeat user they can resume the game
def welcome_onKeyPress(app, key):
    if key == 'space':
        setActiveScreen('wash')

#-------------------------------------------------------------------------------
#draws the instructions for the game
def help_redrawAll(app):
    drawImage(app.image4, 0, 0)
    drawRect(35, 35, 330, 330, border='darkCyan',borderWidth=5, fill=None)
    drawLabel(helpMessage(app), app.width/2, app.height/2, size=15,fill='darkCyan', font='monospace')

#figure out how to print this with new lines 
def helpMessage(app):
    result = ("Welcome to Tamagotchi World!\nAfter being asked a few questions," + 
              "your very own personalized\nTamagotchi Pet will hatch in a few minutes.")
    return result

#random code ignore!
def help_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('welcome')

#-------------------------------------------------------------------------------

def eggGenerator_redrawAll(app):
    drawImage(app.image, 0, 0)
    drawLabel("EGG GENERATOR", 200, 70, size=35, fill='purple', font='monospace', bold=True)
    drawRect(35, 120, 335, 200, fill='plum', border='purple', borderWidth=3)
    drawLabel(eggGenerator_questions(app, app.count), 200, 160, fill='purple', font='monospace', size=18, bold=True)
    drawRect(60, 200, 280, 50, fill='white', border='purple', borderWidth=1.5)
    drawLabel(app.text1, 200, 225, size=20, fill='purple', font='monospace', bold=True)
    drawLabel("Press Enter for next question", 200, 280, fill='purple', size=14, font='monospace', bold=True)

# deals with the special characters first and then adds text to app.text1
def eggGenerator_onKeyPress(app, key):
    if key == 'backspace':
        app.text1 = app.text1[:-1] # slices the last character off bc of backspace
    if key == 'space':
        app.text1 += ' '
    if key == 'enter':
        if app.count == 3:
            app.text1 = ''
            # keeps track of which question is displayed
            app.count = 1 
            app.egg = random.choice(app.eggs)
            egg = app.eggs
            app.indexOfEgg = findBackground(app, egg)
            # if the third question is answered, the egg reveal screen is displayed
            setActiveScreen('eggRevealButton')
        app.text1 = ''
        # updates which question is displayed
        updateQuestion(app)
        
    if key != 'backspace' and key != 'space' and key != 'enter':
        app.text1 += key

    
#this function returns the 
def findBackground(app, egg):
    listOfEggs = app.eggs
    backgrounds = app.backgrounds
    backgroundsBig = app.backgroundsBig
    egg = app.egg
    for indexOfEgg in range(len(listOfEggs)):
        if listOfEggs[indexOfEgg] == egg:
            app.backgroundImage = backgrounds[indexOfEgg]
            app.backgroundImageBig = backgroundsBig[indexOfEgg]
            return indexOfEgg
    
def updateQuestion(app):
    #updates the variable app.question to display the right question that corresponds with app.count
    if app.count == 1:
        app.question = 'What is your favorite color?'
    if app.count == 2:
        app.question = 'How old are you?'
    if app.count == 3:
        app.question = 'Do you prefer books or movies?'
    if app.count != 3:
        app.count += 1


def eggGenerator_questions(app, count):
    # called in the drawLabel() function in eggGenerator_redrawAll to actually draw the question on the screen
    if count == 1:
        return "What is your favorite color?"
    if count == 2:
        return "How old are you?"
    if count == 3:
        return "Do you prefer books or movies?"


#-------------------------------------------------------------------------------
def eggRevealButton_redrawAll(app):
    # displays the egg reveal button alone on the screen 
    drawImage(app.image9, 0, 0)
    app.eggRevealButton.drawButton(app)


def eggRevealButton_onMousePress(app, mouseX, mouseY):
    # if you click the egg reveal button, it will change the scrren to display your pet!
    x1 = app.eggRevealButton.getButtonX()
    y1 = app.eggRevealButton.getButtonY()
    if mouseX > x1 and mouseX < x1 + 300 and mouseY > y1 and mouseY < y1 + 140: #manually wrote in self.width and self.height
        setActiveScreen('eggReveal')

#-------------------------------------------------------------------------------
def eggReveal_redrawAll(app):
    # if statements deals with displaying your pet on the screen
    drawImage(app.image10, 0, 0)
    drawImage(app.egg, 165, 75)
    drawRect(35, 190, 330, 100, fill='moccasin', border='darkGoldenrod', borderWidth=2)
    drawRect(50, 315, 300, 55, fill='green')
    drawLabel('PRESS ENTER TO CONTINUE', 200, 345, fill='white', size=17, font='monospace', bold=True)

    drawLabel("Name your Pet!", 197, 210, size=25, bold=True, fill='darkGoldenrod', font='monospace')
    drawRect(63, 230, 270, 50, fill='white', border='darkGoldenrod', borderWidth=2)
    drawLabel(app.text2, 200, 255, size=25, fill='darkGoldenrod', font='monospace', bold=True)


def eggReveal_onKeyPress(app, key):
    if key == 'backspace':
        app.text2 = app.text2[:-1]
    elif key == 'space':
        app.text2 += ' '
    elif key == 'enter':
        app.petName = app.text2
        app.pet = Pet(170, 250, app.petName, app.egg)
        setActiveScreen('rooms')
    elif key != 'space' and key != 'backspace' and key != 'enter':
        app.text2 += key
        app.petName += key

#-------------------------------------------------------------------------------
#name = f"{app.pet.getPetName(app)}'s Room"
def rooms_redrawAll(app):
    drawImage(app.backgroundImage, 50, 75)
    drawRect(15, 334, 370, 56, fill='darkblue')
    drawLabel(f"{app.pet.getPetName()}'s Room", 200, 360, size=30, bold=True, font='monospace', fill='white')

    app.pet.drawPet(app)
    app.foodButton.drawButtonImage(app)
    app.washButton.drawButtonImage(app)
    #app.gameButton.drawButtonImage(app)
    #app.healthButton.drawButtonImage(app)
    app.sickButton.drawButtonImage(app)

def rooms_onStep(app):
    app.pet.update(app)

def rooms_onMousePress(app, mouseX, mouseY):
    startx1 = app.foodButton.getButtonImageX() 
    starty1 = app.foodButton.getButtonImageY()
    if mouseX > startx1 and mouseX < startx1 + 70 and mouseY > starty1 and mouseY < starty1 + 56: #manually wrote in self.width and self.height
        setActiveScreen('food')

    startx1 = app.washButton.getButtonImageX() 
    starty1 = app.washButton.getButtonImageY()
    if mouseX > startx1 and mouseX < startx1 + 70 and mouseY > starty1 and mouseY < starty1 + 56: #manually wrote in self.width and self.height
        setActiveScreen('wash')

    #startx1 = app.gameButton.getButtonImageX() 
    #starty1 = app.gameButton.getButtonImageY()
    #if mouseX > startx1 and mouseX < startx1 + 70 and mouseY > starty1 and mouseY < starty1 + 56: #manually wrote in self.width and self.height
    #    setActiveScreen('game')

    #startx1 = app.healthButton.getButtonImageX() 
    #starty1 = app.healthButton.getButtonImageY()
    #if mouseX > startx1 and mouseX < startx1 + 70 and mouseY > starty1 and mouseY < starty1 + 56: #manually wrote in self.width and self.height
    #    setActiveScreen('health')

    startx1 = app.sickButton.getButtonImageX() 
    starty1 = app.sickButton.getButtonImageY()
    if mouseX > startx1 and mouseX < startx1 + 70 and mouseY > starty1 and mouseY < starty1 + 56: #manually wrote in self.width and self.height
        setActiveScreen('sick')


   

#-------------------------------------------------------------------------------
def food_redrawAll(app):
    drawRect(30, 30, 340, 340, fill='lightblue', border='darkblue', borderWidth=4)
    app.foodBanner.drawButton(app)
    app.cakeIcon.drawButtonImage(app)
    #drawRect(50, 120, 95, 95, fill='black')
    app.appleIcon.drawButtonImage(app)
    app.eggIcon.drawButtonImage(app)
    app.burgerIcon.drawButtonImage(app)
    #drawRect(50, 245, 95, 95, fill='black')
    app.fruitsIcon.drawButtonImage(app)
    #drawRect(153, 245, 95, 95, fill='black')
    app.coffeeIcon.drawButtonImage(app)
    #drawRect(255, 245, 95, 95, fill='black')

def food_onMousePress(app, mouseX, mouseY):
    app.pet = Pet(170, 250, app.petName, app.egg)
    if mouseX > 50 and mouseX < 50 + 95 and mouseY > 120 and mouseY < 120 + 95:
        app.currentFood = Food(app.cake, app.image22, 150, 90, 50, 50)
        setActiveScreen('eating')
    if mouseX > 153 and mouseX < 153 + 95 and mouseY > 120 and mouseY < 120 + 95:
        app.currentFood = Food(app.image18, app.image22, 150, 90, 50, 50)
        setActiveScreen('eating')
    if mouseX > 255 and mouseX < 255 + 95 and mouseY > 120 and mouseY < 120 + 95:
        app.currentFood = Food(app.apple, app.image22, 150, 90, 50, 50)
        setActiveScreen('eating')
    if mouseX > 50 and mouseX < 50 + 95 and mouseY > 245 and mouseY < 245 + 95:
        app.currentFood = Food(app.burger, app.image22, 150, 90, 50, 50)
        setActiveScreen('eating')
    if mouseX > 153 and mouseX < 153 + 95 and mouseY > 245 and mouseY < 245 + 95:
        app.currentFood = Food(app.fruits, app.image22, 150, 90, 50, 50)
        setActiveScreen('eating')
    if mouseX > 255 and mouseX < 255 + 95 and mouseY > 245 and mouseY < 245 + 95:
        app.currentFood = Food(app.coffee, app.image22, 150, 90, 50, 50)
        setActiveScreen('eating')

def food_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('rooms')

#-------------------------------------------------------------------------------
def eating_redrawAll(app):
    drawImage(app.backgroundImageBig, 0, 0)
    app.pet.drawPet(app)
    app.currentFood.drawFood(app)

    if (app.currentFood.getFoodY()  + 40) == app.pet.getPetY():
        app.currentFood.deleteImage(app)

def eating_onStep(app):
    app.currentFood.update(app)

def eating_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('food')
#-------------------------------------------------------------------------------
def wash_onStep(app):
    app.spriteCounter = (1 + app.spriteCounter) % len(app.sprites)

def wash_redrawAll(app):
    drawImage(app.image23, 0, 0)
    app.pet.drawPetInBathroom(app)
    app.soapButton.drawButton(app)
    app.showerButton.drawButton(app)
    app.washStopButton.drawButton(app)

    if app.soapBoolean == True:
        drawImage(app.soap, app.soapX, app.soapY)

    if app.showerBoolean == True:
        sprite = app.sprites[app.spriteCounter]
        drawImage(sprite, 0, 0)

def wash_onMousePress(app, mouseX, mouseY):
    if mouseX > app.soapButton.getButtonX() and mouseX < app.soapButton.getButtonX() + 106 and mouseY > app.soapButton.getButtonY() and mouseY < app.soapButton.getButtonY() + 70:
        #setActiveScreen('soap')
        app.soapBoolean = True

    if mouseX > app.showerButton.getButtonX() and mouseX < app.showerButton.getButtonX() + 106 and mouseY > app.showerButton.getButtonY() and mouseY < app.showerButton.getButtonY() + 70:
        #setActiveScreen('shower')
        app.showerBoolean = True

    if mouseX > app.washStopButton.getButtonX() and mouseX < app.washStopButton.getButtonX() + 106 and mouseY > app.washStopButton.getButtonY() and mouseY < app.washStopButton.getButtonY() + 70:
        app.soapBoolean = False
        app.showerBoolean = False

def wash_onMouseDrag(app, mouseX, mouseY):
    if app.soapBoolean == True:
        app.soapX = mouseX
        app.soapY = mouseY

def wash_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('rooms')

#-------------------------------------------------------------------------------
def sick_redrawAll(app):
    drawImage(app.image25, 0, 0)
    app.pet.drawPetInHospitalRoom(app)
    drawRect(50, 10, 300, 50, fill='lightBlue', border='cadetBlue')
    drawLabel("Your pet is sick :( Give it an", app.width/2, 25, size=15, bold=True, font='monospace')
    drawLabel("injection to make it feel better!", app.width/2, 45, size=15, bold=True, font='monospace')
    app.injectButton.drawButton(app)
    app.doneButton.drawButton(app)

    if app.syringeBoolean == True:
        drawImage(app.syringe, app.syringeX, app.syringeY)
    
def sick_onMousePress(app, mouseX, mouseY):
    if mouseX > app.injectButton.getButtonX() and mouseX < app.injectButton.getButtonX() + 155 and mouseY > app.injectButton.getButtonY() and mouseY < app.injectButton.getButtonY() + 68:
        app.syringeBoolean = True
    if mouseX > app.doneButton.getButtonX() and mouseX < app.doneButton.getButtonX() + 90 and mouseY > app.doneButton.getButtonY() and mouseY < app.doneButton.getButtonY() + 42:
        setActiveScreen('rooms')

def sick_onMouseDrag(app, mouseX, mouseY):
    app.syringeX = mouseX
    app.syringeY = mouseY

def sick_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('rooms')

#-------------------------------------------------------------------------------
def injection_redrawAll(app):
    drawImage(app.image25, 0, 0)
    app.pet.drawPetInHospitalRoom(app)
    drawRect(50, 10, 300, 50, fill='lightBlue', border='cadetBlue')
    drawLabel("Your pet is sick :( Give it an", app.width/2, 25, size=15, bold=True, font='monospace')
    drawLabel("injection to make it feel better!", app.width/2, 45, size=15, bold=True, font='monospace')
    app.injectButton.drawButton(app)
    app.doneButton.drawButton(app)
    drawImage(app.syringe, app.syringeX, app.syringeY)

def injection_onMousePress(app, mouseX, mouseY):
    #app.doneButton = Button(215, 68, 90, 42, 'DONE', 'lightBlue', 'cadetBlue', 'black', 22)
    #if mouseX > app.injectButton.getButtonX() and mouseX < app.injectButton.getButtonX() + 155 and mouseY > app.injectButton.getButtonY() and mouseY < app.injectButton.getButtonY() + 68:

    if mouseX > app.doneButton.getButtonX() and mouseX < app.doneButton.getButtonX() + 90 and mouseY > app.doneButton.getButtonY() and mouseY < app.doneButton.getButtonY() + 42:
        setActiveScreen('rooms')

def injection_onMouseDrag(app, mouseX, mouseY):
    app.syringeX = mouseX
    app.syringeY = mouseY

def injection_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('sick')
#-------------------------------------------------------------------------------

def game_redrawAll(app):
    drawRect(0, 0, 400, 400, fill='lightCoral')
    app.pongButton.drawButton(app)
    app.tictactoeButton.drawButton(app)
    drawLabel('TOE', 293, 225, fill='white', font='monospace', size=30, bold=True)

def game_onMousePress(app, mouseX, mouseY):
    pongx1 = app.pongButton.getButtonX() 
    pongy1 = app.pongButton.getButtonY()
    if mouseX > pongx1 and mouseX < pongx1 + 150 and mouseY > pongy1 and mouseY < pongy1 + 150: #manually wrote in self.width and self.height
        setActiveScreen('pong')

    tx1 = app.tictactoeButton.getButtonX()
    ty1 = app.tictactoeButton.getButtonY()
    if mouseX > tx1 and mouseX < tx1 + 150 and mouseY > ty1 and mouseY < ty1 + 150: #manually wrote in self.width and self.height
        setActiveScreen('tictactoe')


def game_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('rooms')

#-------------------------------------------------------------------------------
def pong_redrawAll(app):
    pass

def pong_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('game')

#-------------------------------------------------------------------------------
def tictactoe_redrawAll(app):
    pass

def tictactoe_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('game')

#-------------------------------------------------------------------------------

def health_redrawAll(app):
    pass

def health_onKeyPress(app, key):
    if key == 'r':
        setActiveScreen('rooms')




def main():
    runAppWithScreens(initialScreen='welcome')

if __name__ == '__main__':
    main()