from tkinter import *
from tkinter import messagebox
from random import randint
from enum import Enum

score = 0
ai_mode = False

class TypeChangeScore(Enum):
    ADD = "Add"
    MULTIPLY = "Multiply"
    MINUS = "Minus"

class FlyingObject:
    def __init__(self):
        self.size = 40
        self.speed = randint(1, 3)
        self.x = randint(0, 600)
        self.y = 0
        self.color = ""
        self.type = ""
        self.gravity = True

    def __del__(self):
        canvas.delete(self.object)   

    def fall(self):
        if self.gravity:
            canvas.move(self.object, 0, self.speed)

    def clicked(self, event):
        if self.object:
            coords = canvas.coords(self.object)
            if coords[0] <= event.x <= coords[2] and coords[1] <= event.y <= coords[3]:
                return True
            return False

class Square(FlyingObject):
    def __init__(self):
        super().__init__()
        self.color = "red"
        self.type = "square"
        self.object = canvas.create_rectangle(self.x, self.y, self.x + self.size, self.y + self.size, fill=self.color)
    
    def fall(self):
        super().fall()
        if canvas.coords(self.object)[1] > 640:
            global score
            if score != 0:
                updateScore(TypeChangeScore.MINUS, 1)
            labelScore.config(text=f"Score: {score}")
            gameObjects.remove(self)

class Shape(FlyingObject):
    def __init__(self):
        super().__init__()
        self.color = "green"
        self.type = "shape"
        self.object = canvas.create_oval(self.x, self.y, self.x + self.size, self.y + self.size, fill=self.color)

    def fall(self):
        super().fall()
        if canvas.coords(self.object)[1] > 640:
            if self.object:
                gameObjects.remove(self)

class Rectangle(FlyingObject):
    def __init__(self):
        super().__init__()
        self.color = "blue"
        self.type = "rectangle"
        self.object = canvas.create_rectangle(self.x, self.y, self.x * self.size, self.y + self.size, fill=self.color)

    def fall(self):
        super().fall()
        if canvas.coords(self.object)[1] > 640:
            global score
            labelScore.config(text=f"Score: {score}")
            gameObjects.remove(self)

class SquareSpeedChanger(FlyingObject):
    def __init__(self):
        super().__init__()
        self.color = "pink"
        self.type = "squareSpeedChanger"
        self.object = canvas.create_rectangle(self.x, self.y, self.x + self.size, self.y + self.size, fill=self.color)
    
    def fall(self):
        super().fall()
        if canvas.coords(self.object)[1] > 640:
            gameObjects.remove(self)

class RectangleStopGravity(FlyingObject):
    def __init__(self):
        super().__init__()
        self.color = "cyan"
        self.type = "rectangleStopGravity"
        self.object = canvas.create_rectangle(self.x, self.y, self.x * self.size, self.y + self.size, fill=self.color)

    def fall(self):
        super().fall()
        if canvas.coords(self.object)[1] > 640:
            global score
            if score >= 2:
                updateScore(TypeChangeScore.MINUS, 2)
            labelScore.config(text=f"Score: {score}")
            gameObjects.remove(self)

class SquareWithText(FlyingObject):
    def __init__(self):
        super().__init__()
        self.color = "red"
        self.type = "squareWithText"
        self.object = canvas.create_rectangle(self.x, self.y, self.x + self.size, self.y + self.size, fill=self.color)
        self.text = Label(app, text="Hello, world! I square but with text!")
        self.text.place(x = self.x, y = self.y)

    def __del__(self):
        super().__del__()
        self.text.destroy()
    
    def fall(self):
        super().fall()
        coords = canvas.coords(self.object)

        self.text.place(x = coords[0], y = coords[1])

        if canvas.coords(self.object)[1] > 640:
            global score
            if score != 0:
                updateScore(TypeChangeScore.MINUS, 1)
            labelScore.config(text=f"Score: {score}")
            gameObjects.remove(self)

def on_clicked(event):
    for object in gameObjects:
        if object.clicked(event):
            global score
            if object.type == "square":
                updateScore(TypeChangeScore.ADD, 1)
            elif object.type == "shape" and score >= 2:
                updateScore(TypeChangeScore.MINUS, 2)
            elif object.type == "rectangle":
                updateScore(TypeChangeScore.MULTIPLY, 2)
            elif object.type == "squareSpeedChanger":
                objectTarget = randint(0, len(gameObjects) - 1)
                gameObjects[objectTarget].speed = randint(1, 3)
            elif object.type == "rectangleStopGravity":
                for __gameObject__ in gameObjects:
                    __gameObject__.gravity = False
            elif object.type == "squareWithText":
                updateScore(TypeChangeScore.ADD, 1)
            labelScore.config(text=f"Score: {score}")
            gameObjects.remove(object)

app = Tk()
app.title("Falling Squares")
app.geometry("600x740")
app.resizable(False, False)

canvas = Canvas(app, width=600, height=600, bg="white")
canvas.pack()

gameObjects = [Square(), Shape(), Rectangle()]

def updateScore(typeChange: TypeChangeScore, value: int):
    global score

    if typeChange == TypeChangeScore.ADD:
        score += value
    elif typeChange == TypeChangeScore.MULTIPLY:
        score *= value
    elif typeChange == TypeChangeScore.MINUS:
        score -= value
    labelScore.config(text=f"Score: {score}")

def spawn():
    for i in range(randint(1, 3)):
        objectType = randint(0, 5)
        print(objectType)
        if objectType == 0:
            gameObjects.append(Square())
        elif objectType == 1:
            gameObjects.append(Shape())
        elif objectType == 2:
            gameObjects.append(Rectangle())
        elif objectType == 3:
            gameObjects.append(SquareSpeedChanger())
        elif objectType == 4:
            gameObjects.append(RectangleStopGravity())
        elif objectType == 5:
            gameObjects.append(SquareWithText())

    app.after(1000, spawn)

def update():
    global gameObjects
    for object in gameObjects:
        object.fall()
    if len(gameObjects) == 0:
        app.destroy()
        messagebox.showinfo("Falling Squares", "Game over", detail=f"Score: {score}")
    elif score >= 1000:
        app.destroy()
        messagebox.showinfo("Falling Squares", "Congratulations, you have scored more than 1000 points!", detail=f"Score: {score}")
    app.after(10, update)

def AI():
    take = ["square", "rectangle", "rectangleStopGravity", "squareWithText"]
    global ai_mode
    global score
    print("AI")

    if ai_mode:
        for object in gameObjects:
            if object.type == take[0] or object.type == [3]:
                updateScore(TypeChangeScore.ADD, 1)
                gameObjects.remove(object)
            elif object.type == take[1]:
                updateScore(TypeChangeScore.MULTIPLY, 2)
                gameObjects.remove(object)
            elif object.type == take[2]:
                objectTarget = randint(0, len(gameObjects) - 1)
                gameObjects[objectTarget].speed = randint(1, 3)
                labelScore.config(text=f"Score: {score}")
                gameObjects.remove(object)
                
    app.after(1000, AI)

def change_AI_mode():
    global ai_mode

    ai_mode = not ai_mode
    if ai_mode:
        messagebox.showinfo("Falling Squares", "AI mode is on!", detail="You click on button 'Turn on/off AI mode'")
    else:
        messagebox.showinfo("Falling Squares", "AI mode is off!", detail="You click on button 'Turn on/off AI mode'")

labelScore = Label(app, text=f"Score: {score}")
labelScore.pack()

buttonAI = Button(app, text="Turn on/off AI mode", command=change_AI_mode)
buttonAI.pack()

update()
spawn()
AI()

canvas.bind("<Button-1>", on_clicked)
app.mainloop()
