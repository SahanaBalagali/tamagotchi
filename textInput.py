# Super simple text input demo
# mdtaylor 4/18
from cmu_graphics import *

def onAppStart(app):
    app.text = ""

def onKeyPress(app, key):
    #You'll want to add some extra logic here to handle special keys...
    app.text += key

def redrawAll(app):
    drawLabel("Type some stuff!", app.width/2, app.height/3, size = 36)
    drawLabel(app.text, app.width/2, app.height/2, size = 36)
    
runApp(width=600, height=600)