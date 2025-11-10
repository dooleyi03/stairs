
import turtle as t


def displayScreenInfinitely():
    t.mainloop()


def setTurtlePosition(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def returnTurtlePosition(x, y):
    t.goto(x, y)
    t.pendown()

def maximizeWindow():
    screen = t.Screen()
    screen.setup(width=1.0, height=1.0)


def drawAStairCase(numSteps, stepSize):
    for step in range(numSteps):
        t.left(90)
        t.forward(stepSize)
        t.right(90)
        t.forward(stepSize)
    t.right(90)
    t.forward(stepSize * numSteps)
    t.left(90)
    t.forward(25)

def drawSeriesOfStairs(numStaircases):
    for stair in range(1, numStaircases + 1):
        drawAStairCase(stair, 25)



def main():
    # Specify the shape of the turtle, i.e., turtle, circle, square, arrow, triangle, classic.
    t.shape("turtle")
    t.shapesize(stretch_wid=2.0, stretch_len=2.0)

    # “fastest”: 0, “fast”: 10, “normal”: 6, "slow”: 3, “slowest”: 1
    t.speed('fastest')
    t.title('Isabel Dooley: Drawing Rectangles')
    maximizeWindow()
    myScreen = t.Screen()
    maxScreenWidth = myScreen.window_width()
    maxScreenHeight = myScreen.window_height()
    print(f"Width: {maxScreenWidth}\nHeight: {maxScreenHeight}")
    screenMargin = 25

    setTurtlePosition(-maxScreenWidth / 2 + screenMargin, maxScreenHeight / 2 - screenMargin)
    textTobeDisplayed = f"Your Screen Resolution: {maxScreenWidth} X {maxScreenHeight}"
    t.write(textTobeDisplayed, font=('Helvetica', 16))

    setTurtlePosition(-maxScreenWidth / 2 + screenMargin, 0)

    # Start your code here to instruct turtle pen to draw a landscape of stairs.
    #drawSeriesOfStairs(4)

    # Challenge Problem Code
    drawSeriesOfStairs(8)
    setTurtlePosition(-maxScreenWidth / 2 + screenMargin, -3 * screenMargin)
    t.write("The Landscape of Stairs", font=('Helvetica', 16))

    t.hideturtle()
    displayScreenInfinitely()


if __name__ == '__main__':
    main()

