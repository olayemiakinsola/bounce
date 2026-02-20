from tkinter import *
import random
import time

j=Tk() #for creating a new tkinter window comment
j.title('BOUNCE') # for giving a window a name/title/caption
j.resizable(0,0) # for making sure the size is not changed(maximised/minimized)
j.wm_attributes('-topmost',1)#to make sure that the window is always on top of all other windows
g=Canvas(j,width=500,height=400,bd=0,highlightthickness=0) #bd means border,and it is 0 because i don't want any border for my canvas. The same for highlightthickness,i don't want the outline of my canvas to be thickend
g.pack() # for telling the canvas to size itself according to the width and height i have given it previously
j.update() # for telling the window to prepare/initialise/begin itself for the animation in our game

class Ball:
    def __init__(self,g,paddle,score,color):
        self.g=g
        self.paddle=paddle
        self.score=score
        self.k=g.create_oval(10,10,25,25,fill=color)
        self.g.move(self.k,240,190)
        r=[-3,-2,-1,1,2,3]
        random.shuffle(r)
        self.x=r[0]
        self.y=-3
        self.g_height=self.g.winfo_height()
        self.g_width=self.g.winfo_width()
        self.hit_bottom=False

    def hit_paddle(self, pos):
        paddle_pos = self.g.coords(self.paddle.k)
        if pos[2] >= paddle_pos[0] and pos[0] <= paddle_pos[2]:
            if pos[3] >= paddle_pos[1] and pos[3] <= paddle_pos[3]:
                self.x += self.paddle.x
                self.score.hit()
                return True
        return False
    
    def draw(self):
        self.g.move(self.k,self.x,self.y)
        pos=self.g.coords(self.k)
        if pos[1] <=0:
            self.y=3
        if pos[3]>=self.g_height:
            self.hit_bottom=True
        if self.hit_paddle(pos)==True:
            self.y= -3
        if pos[0]<=0:
            self.x=3
        if pos[2]>=self.g_width:
            self.x=-3
        print(pos)

class Paddle:
    def __init__(self,g,color):
        self.g=g
        self.k=g.create_rectangle(0,0,100,10,fill=color)
        self.g.move(self.k,200,300)
        self.x=0
        self.g_width=self.g.winfo_width()
        self.started=False
        self.g.bind_all('<KeyPress-Left>',self.move_left)
        self.g.bind_all('<KeyPress-Right>',self.move_right)
        self.g.bind_all('<Button-1>',self.start_game)

    def draw(self):
        self.g.move(self.k,self.x,0)
        pos=self.g.coords(self.k)
        if pos[0]<=0:
            self.x=0
        elif pos[2]>=self.g_width:
            self.x=0

    def move_left(self,event):
        self.x= -5

    def move_right(self,event):
        self.x= 5

    def start_game(self,event):
        self.started=True

class Score():
    def __init__(self,g,color):
        self.score=0
        self.g=g
        self.k=g.create_text(450,10,text=self.score,fill=color)

    def hit(self):
        self.score += 1
        self.g.itemconfig(self.k,text=self.score)

score=Score(g,'green')
paddle=Paddle(g,'blue')
ball=Ball(g,paddle,score,'red')
game_over_text=g.create_text(250,200,text='GAME OVER',font=('Arial',24,'bold'),state='hidden')

while 1:
    if ball.hit_bottom==False and paddle.started==True:
        ball.draw()
        paddle.draw()
    if ball.hit_bottom==True:
        time.sleep(1)
        g.itemconfig(game_over_text,state='normal')
    j.update_idletasks()
    j.update()
    time.sleep(0.01)