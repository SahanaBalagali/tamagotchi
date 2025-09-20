from cmu_graphics import *
import math
import textwrap

def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def drawLabelWithNewLine(x, y, text, fill, font, size):
    lines = textwrap.fill(text, width=15)
    linesList = lines.split('\n')
    yOffset = 0
    for line in linesList:
        drawLabel(line, x, y + yOffset, fill=fill, font=font, size=size)
        yOffset += size + 5